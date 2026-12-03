"""Chunked streaming helpers used by the 3.0 pipeline runtime."""

from quasar.compat import deprecated


def read_chunks(path, chunk_size=65536):
    """Yield raw byte chunks from a file."""
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            yield chunk


@deprecated(
    symbol="quasar.io.streaming.read_all",
    replacement="quasar.io.streaming.read_chunks",
    remove_in="3.0",
)
def read_all(path):
    """Read the whole file and return it as one byte string."""
    with open(path, "rb") as handle:
        return handle.read()


def write_stream(path, chunks):
    """Write an iterable of byte chunks to a file."""
    with open(path, "wb") as handle:
        for chunk in chunks:
            handle.write(chunk)
