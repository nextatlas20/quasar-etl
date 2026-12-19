"""Internal shims kept for the 2.x to 3.x migration window."""

from quasar.compat import deprecated


@deprecated(
    symbol="quasar._internal.shims.patch_old_import",
    replacement="quasar._internal.shims.patch_import",
    remove_in="3.0",
)
def patch_old_import(module_name):
    """Rewrite a 2.x import path to the 3.x layout."""
    return module_name.replace("quasar.legacy", "quasar")


def patch_import(module_name):
    """Rewrite a 2.x import path to the 3.x layout."""
    return module_name.replace("quasar.legacy", "quasar")
