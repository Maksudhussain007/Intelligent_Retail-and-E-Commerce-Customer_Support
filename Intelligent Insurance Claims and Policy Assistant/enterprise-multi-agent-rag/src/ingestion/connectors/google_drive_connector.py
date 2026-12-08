"""Google Drive connector (requires google-api-python-client & OAuth credentials)."""

from pathlib import Path


class GoogleDriveConnector:
    def __init__(self, credentials_json_path: str | None = None) -> None:
        self.credentials_json_path = credentials_json_path

    def list_files(self, folder_id: str) -> list[dict[str, str]]:
        try:
            from google.oauth2 import service_account
            from googleapiclient.discovery import build
        except ImportError as exc:
            raise RuntimeError("google-api-python-client is required for GoogleDriveConnector.") from exc
        if not self.credentials_json_path:
            raise RuntimeError("Google Drive credentials_json_path not configured.")
        creds = service_account.Credentials.from_service_account_file(self.credentials_json_path)
        service = build("drive", "v3", credentials=creds)
        res = service.files().list(q=f"'{folder_id}' in parents", fields="files(id, name)").execute()
        return res.get("files", [])

    def download_file(self, file_id: str, destination: str | Path) -> Path:
        raise NotImplementedError("Use Google Drive MediaIoBaseDownload with live credentials.")
