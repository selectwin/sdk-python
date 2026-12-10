"""Runtime helpers shared by the generated resources (stable; hand-written)."""

from __future__ import annotations

from typing import Any, Awaitable, Callable, Dict, Optional, TypeVar

import httpx

from ._core.types import UNSET, Unset
from .errors import APIConnectionError, SelectwinError

T = TypeVar("T")


def call(fn: Callable[..., T], /, **kwargs: Any) -> T:
    """Invoke a generated ``sync`` op, normalising transport failures.

    Typed API errors are raised by the response hook and pass through untouched;
    only genuine connection failures are wrapped as :class:`APIConnectionError`.
    """
    try:
        return fn(**kwargs)
    except SelectwinError:
        raise
    except httpx.HTTPError as exc:  # network/timeout after retries
        raise APIConnectionError(f"Request to Selectwin failed: {exc}", raw=exc) from exc


async def acall(fn: Callable[..., Awaitable[T]], /, **kwargs: Any) -> T:
    """Async counterpart of :func:`call`."""
    try:
        return await fn(**kwargs)
    except SelectwinError:
        raise
    except httpx.HTTPError as exc:
        raise APIConnectionError(f"Request to Selectwin failed: {exc}", raw=exc) from exc


def as_model(value: Any, model_cls: Any) -> Any:
    """Coerce a plain ``dict`` request body into its generated model (via ``from_dict``)."""
    if isinstance(value, dict):
        return model_cls.from_dict(value)
    return value


def resolve_account(explicit: Any, bound: Optional[str]) -> Any:
    """The ``x_selectwin_account`` to hand an op that declares the ``X-Selectwin-Account`` header.

    An explicit value wins; else the sub-account the client is bound to; else ``UNSET`` (the header is not sent).
    ``None`` counts as "not given". The generated resources call this ONLY for ops whose signature takes the header:
    the server switches tenant on any route, so an op that does not declare it must never receive it.
    """
    if explicit is not None and not isinstance(explicit, Unset):
        return explicit
    return UNSET if bound is None else bound


def bind_account(kwargs: Dict[str, Any], bound: Optional[str]) -> Dict[str, Any]:
    """``kwargs`` with ``x_selectwin_account`` resolved by :func:`resolve_account` (for the ``**kwargs`` methods)."""
    return {**kwargs, "x_selectwin_account": resolve_account(kwargs.get("x_selectwin_account"), bound)}
