"""Azure Blob Storage connector (requires azure-storage-blob credentials)."""

from pathlib import Path


class AzureBlobConnector:
    def __init__(self, connection_string: str, container_name: str) -> None:
        self.connection_string = connection_string
        self.container_name = container_name

    def _container_client(self):
        try:
            from azure.storage.blob import ContainerClient
        except ImportError as exc:
            raise RuntimeError("azure-storage-blob is required for AzureBlobConnector.") from exc
        return ContainerClient.from_connection_string(self.connection_string, self.container_name)

    def list_blobs(self, prefix: str = "") -> list[str]:
        client = self._container_client()
        return [blob.name for blob in client.list_blobs(name_starts_with=prefix)]

    def download_blob(self, blob_name: str, destination: str | Path) -> Path:
        dest = Path(destination)
        dest.parent.mkdir(parents=True, exist_ok=True)
        blob_client = self._container_client().get_blob_client(blob_name)
        dest.write_bytes(blob_client.download_blob().readall())
        return dest
