"""AWS S3 document connector (requires boto3 and AWS credentials in deployment)."""

from pathlib import Path


class S3Connector:
    def __init__(self, bucket: str, prefix: str = "") -> None:
        self.bucket = bucket
        self.prefix = prefix

    def _client(self):
        try:
            import boto3
        except ImportError as exc:
            raise RuntimeError("boto3 is required for S3Connector.") from exc
        return boto3.client("s3")

    def list_objects(self) -> list[str]:
        client = self._client()
        resp = client.list_objects_v2(Bucket=self.bucket, Prefix=self.prefix)
        return [obj["Key"] for obj in resp.get("Contents", [])]

    def download_file(self, key: str, destination: str | Path) -> Path:
        dest = Path(destination)
        dest.parent.mkdir(parents=True, exist_ok=True)
        self._client().download_file(self.bucket, key, str(dest))
        return dest
