"""Amazon S3 connector."""


class S3Bucket:
    """Thin wrapper around an S3 bucket handle."""

    def __init__(self, bucket, prefix=""):
        self.bucket = bucket
        self.prefix = prefix

    def key(self, name):
        return f"{self.prefix}{name}" if self.prefix else name
