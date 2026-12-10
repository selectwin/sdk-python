"""Every generated op is reachable from the client, and X-Selectwin-Account goes only where the spec declares it.

A tag generated in ``_core/api`` but not wired to the client, or an op left without a method, ships dead API surface.
An op that declares ``X-Selectwin-Account`` but drops the bound account acts as the platform instead of the
sub-account; an op that does NOT declare it but sends it acts as the sub-account where the platform was meant (the
server switches tenant on ANY route, so on ``/v1/marketplace/*`` it breaks the call). These tests read the generated
core itself, so a re-sync that adds a tag or an op fails here until ``scripts/gen_resources.py`` is re-run.
"""

import importlib
import importlib.util
import inspect
import pkgutil
import types
from pathlib import Path

import httpx
import pytest
import respx

import selectwin._core.api as core_api
from selectwin import AsyncSelectwin, NotFoundError, Selectwin, resources

HOST = "api.selectwin.io"
KEY = "sk_test_abc"
ACCT = "bus_1a2B"
OTHER = "bus_other9"
HEADER = "x-selectwin-account"
NOT_FOUND = httpx.Response(404, json={"error": {"code": "not_found"}})


def _load_attr_override():
    # The generator owns the tag -> client attribute overrides (products_variants -> variants); read them from it.
    path = Path(__file__).resolve().parents[1] / "scripts" / "gen_resources.py"
    spec = importlib.util.spec_from_file_location("_gen_resources_for_tests", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ATTR_OVERRIDE


ATTR_OVERRIDE = _load_attr_override()


def _tags():
    return sorted(m.name for m in pkgutil.iter_modules(core_api.__path__) if m.ispkg)


def _op_modules(tag):
    pkg = importlib.import_module(f"{core_api.__name__}.{tag}")
    return [importlib.import_module(f"{pkg.__name__}.{m.name}") for m in pkgutil.iter_modules(pkg.__path__) if not m.ispkg]


def _referenced_names(fn):
    """Every global/attribute name a function's code references, nested lambdas (the pagers) included."""
    names, stack = set(), [fn.__code__]
    while stack:
        code = stack.pop()
        names.update(code.co_names)
        stack.extend(c for c in code.co_consts if isinstance(c, types.CodeType))
    return names


def _public_methods(ns_cls):
    return {name: fn for name, fn in vars(ns_cls).items() if inspect.isfunction(fn) and not name.startswith("_")}


# --- coverage -----------------------------------------------------------------------------------------------------


def test_every_generated_tag_is_a_namespace_on_both_clients():
    tags = _tags()
    assert tags, "no generated tags found under selectwin/_core/api"
    registered = {attr: (sync_cls, async_cls) for attr, sync_cls, async_cls in resources.NAMESPACES}
    assert len(registered) == len(resources.NAMESPACES), "two namespaces share one client attribute"
    clients = [(Selectwin(KEY), 0), (AsyncSelectwin(KEY), 1)]
    for tag in tags:
        attr = ATTR_OVERRIDE.get(tag, tag)
        assert attr in registered, f"_core/api/{tag} has no namespace in NAMESPACES (re-run scripts/gen_resources.py)"
        for sw, i in clients:
            ns = getattr(sw, attr, None)
            assert type(ns) is registered[attr][i], f"{type(sw).__name__}.{attr} is not wired"
            assert ns.raw is importlib.import_module(f"{core_api.__name__}.{tag}")
    assert sorted(registered) == sorted(ATTR_OVERRIDE.get(t, t) for t in tags), "a namespace has no generated tag"


def test_every_generated_op_has_a_method_and_the_header_only_where_declared():
    by_attr = {attr: (sync_cls, async_cls) for attr, sync_cls, async_cls in resources.NAMESPACES}
    seen_ops = with_header = 0
    for tag in _tags():
        sync_cls, async_cls = by_attr[ATTR_OVERRIDE.get(tag, tag)]
        for op in _op_modules(tag):
            seen_ops += 1
            aliases = {name for name, value in vars(resources).items() if value is op}
            assert aliases, f"{op.__name__} is not imported by resources.py (re-run scripts/gen_resources.py)"
            declares = "x_selectwin_account" in inspect.signature(op.sync).parameters
            with_header += declares
            for ns_cls in (sync_cls, async_cls):
                methods = [
                    (name, fn) for name, fn in _public_methods(ns_cls).items() if aliases & _referenced_names(fn)
                ]
                assert methods, f"{op.__name__} has no method on {ns_cls.__name__}"
                for name, fn in methods:
                    wired = bool({"resolve_account", "bind_account"} & _referenced_names(fn))
                    assert wired == declares, (
                        f"{ns_cls.__name__}.{name}: the op {'declares' if declares else 'does NOT declare'} "
                        f"X-Selectwin-Account but the method {'does not pass' if declares else 'passes'} the account"
                    )
    assert seen_ops and with_header, "the walk found no ops, or none that declares the header"


# --- the bound client ---------------------------------------------------------------------------------------------


def test_with_account_returns_a_bound_copy_sharing_the_http_client():
    sw = Selectwin(KEY)
    sub = sw.with_account(ACCT)
    assert type(sub) is Selectwin and sub is not sw
    assert sub.http is sw.http  # no new connection pool
    assert sub.account == ACCT and sw.account is None  # the parent stays unbound
    assert sub.transactions is not sw.transactions
    assert callable(sub.webhooks.construct_event)
    assert sub.with_account(OTHER).account == OTHER

    asw = AsyncSelectwin(KEY)
    asub = asw.with_account(ACCT)
    assert type(asub) is AsyncSelectwin and asub.http is asw.http and asub.account == ACCT


@pytest.mark.parametrize(
    "bad", ["", "bus_", "acc_1", "BUS_1", "bus-1", " bus_1", "bus_1 2", "bus_1\n", "bus_1\r\nX-Evil: 1", "bus_é1", 123]
)
def test_a_malformed_account_is_refused(bad):
    with pytest.raises(ValueError):
        Selectwin(KEY).with_account(bad)
    with pytest.raises(ValueError):
        Selectwin(KEY, account=bad)
    with pytest.raises(ValueError):
        AsyncSelectwin(KEY).with_account(bad)


def test_with_account_refuses_none():
    with pytest.raises(ValueError):
        Selectwin(KEY).with_account(None)  # type: ignore[arg-type]


# --- what goes on the wire ----------------------------------------------------------------------------------------


def _header_of(route):
    return route.calls.last.request.headers.get(HEADER)


@respx.mock
def test_a_bound_client_sends_the_header_on_an_op_that_declares_it():
    route = respx.route(method="GET", host=HOST, path="/v1/transactions/tra_1").mock(return_value=NOT_FOUND)
    with pytest.raises(NotFoundError):
        Selectwin(KEY).with_account(ACCT).transactions.retrieve("tra_1")
    assert _header_of(route) == ACCT
    with pytest.raises(NotFoundError):
        Selectwin(KEY, account=ACCT).transactions.retrieve("tra_1")  # bound at construction
    assert _header_of(route) == ACCT


@respx.mock
def test_a_bound_client_sends_the_header_on_a_paginated_list():
    route = respx.route(method="GET", host=HOST, path="/v1/transactions").mock(return_value=NOT_FOUND)
    with pytest.raises(NotFoundError):
        Selectwin(KEY).with_account(ACCT).transactions.list(limit=1).first()
    assert _header_of(route) == ACCT


@respx.mock
def test_a_bound_client_never_sends_the_header_on_a_marketplace_op():
    one = respx.route(method="GET", host=HOST, path="/v1/marketplace/sub-accounts/bus_2").mock(return_value=NOT_FOUND)
    many = respx.route(method="GET", host=HOST, path="/v1/marketplace/sub-accounts").mock(return_value=NOT_FOUND)
    sub = Selectwin(KEY).with_account(ACCT)
    with pytest.raises(NotFoundError):
        sub.marketplace.retrieve_sub_account("bus_2")
    assert HEADER not in one.calls.last.request.headers
    with pytest.raises(NotFoundError):
        sub.marketplace.list_sub_accounts().first()
    assert HEADER not in many.calls.last.request.headers


@respx.mock
def test_an_op_that_does_not_declare_the_header_refuses_an_explicit_one():
    route = respx.route().mock(return_value=NOT_FOUND)
    with pytest.raises(TypeError):
        Selectwin(KEY).marketplace.retrieve_sub_account("bus_2", x_selectwin_account=OTHER)
    assert route.call_count == 0


@respx.mock
def test_an_unbound_client_never_sends_the_header():
    tx = respx.route(method="GET", host=HOST, path="/v1/transactions/tra_1").mock(return_value=NOT_FOUND)
    lst = respx.route(method="GET", host=HOST, path="/v1/transactions").mock(return_value=NOT_FOUND)
    mkt = respx.route(method="GET", host=HOST, path="/v1/marketplace/sub-accounts/bus_2").mock(return_value=NOT_FOUND)
    sw = Selectwin(KEY)
    with pytest.raises(NotFoundError):
        sw.transactions.retrieve("tra_1")
    with pytest.raises(NotFoundError):
        sw.transactions.list().first()
    with pytest.raises(NotFoundError):
        sw.marketplace.retrieve_sub_account("bus_2")
    for route in (tx, lst, mkt):
        assert HEADER not in route.calls.last.request.headers


@respx.mock
def test_an_explicit_account_wins_over_the_bound_one():
    tx = respx.route(method="GET", host=HOST, path="/v1/transactions/tra_1").mock(return_value=NOT_FOUND)
    lst = respx.route(method="GET", host=HOST, path="/v1/transactions").mock(return_value=NOT_FOUND)
    sub = Selectwin(KEY).with_account(ACCT)
    with pytest.raises(NotFoundError):
        sub.transactions.retrieve("tra_1", x_selectwin_account=OTHER)
    assert _header_of(tx) == OTHER
    with pytest.raises(NotFoundError):
        sub.transactions.list(x_selectwin_account=OTHER).first()
    assert _header_of(lst) == OTHER
    with pytest.raises(NotFoundError):
        Selectwin(KEY).transactions.retrieve("tra_1", x_selectwin_account=OTHER)  # per call, no binding
    assert _header_of(tx) == OTHER


@respx.mock
async def test_async_bound_client_sends_the_header_only_where_declared():
    tx = respx.route(method="GET", host=HOST, path="/v1/transactions/tra_1").mock(return_value=NOT_FOUND)
    mkt = respx.route(method="GET", host=HOST, path="/v1/marketplace/sub-accounts/bus_2").mock(return_value=NOT_FOUND)
    async with AsyncSelectwin(KEY) as sw:
        sub = sw.with_account(ACCT)
        with pytest.raises(NotFoundError):
            await sub.transactions.retrieve("tra_1")
        assert _header_of(tx) == ACCT
        with pytest.raises(NotFoundError):
            await sub.marketplace.retrieve_sub_account("bus_2")
        assert HEADER not in mkt.calls.last.request.headers
        with pytest.raises(NotFoundError):
            await sw.transactions.retrieve("tra_1")
        assert HEADER not in tx.calls.last.request.headers
