"""Chunked streaming helpers used by the 3.0 pipeline runtime."""


def read_chunks(path, chunk_size=65536):
    """Yield raw byte chunks from a file."""
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            yield chunk


def write_stream(path, chunks):
    """Write an iterable of byte chunks to a file."""
    with open(path, "wb") as handle:
        for chunk in chunks:
            handle.write(chunk)
