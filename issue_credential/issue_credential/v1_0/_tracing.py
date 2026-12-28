"""Tracing compatibility for ACA-Py 1.8 (sync) and 1.9+ (async)."""

from inspect import isawaitable

from acapy_agent.utils.tracing import trace_event as _trace_event


async def trace_event(*args, **kwargs) -> float:
    """Call ACA-Py's trace_event, awaiting the result only if it is async."""
    result = _trace_event(*args, **kwargs)
    return await result if isawaitable(result) else result
