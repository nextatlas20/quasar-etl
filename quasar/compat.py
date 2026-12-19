"""Compatibility helpers shared across the quasar package."""

import functools
import warnings


def deprecated(*, symbol, replacement, remove_in):
    """Mark a public callable or class as deprecated.

    ``symbol`` is the fully-qualified name of the deprecated object,
    ``replacement`` is the fully-qualified name of its replacement and
    ``remove_in`` is the first release that will no longer ship it.
    """
    def decorator(obj):
        @functools.wraps(obj)
        def wrapper(*args, **kwargs):
            warnings.warn(
                f"{symbol} is deprecated and will be removed in {remove_in}; "
                f"use {replacement} instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return obj(*args, **kwargs)
        return wrapper
    return decorator
