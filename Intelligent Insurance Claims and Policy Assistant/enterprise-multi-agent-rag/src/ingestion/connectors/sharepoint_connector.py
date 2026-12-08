"""SharePoint connector using Microsoft Graph API."""

import httpx
from pathlib import Path


class SharePointConnector:
    def __init__(self, site_id: str, access_token: str) -> None:
        self.site_id = site_id
        self.access_token = access_token

    def list_drive_items(self) -> list[dict]:
        url = f"https://graph.microsoft.com/v1.0/sites/{self.site_id}/drive/root/children"
        resp = httpx.get(url, headers={"Authorization": f"Bearer {self.access_token}"}, timeout=15.0)
        resp.raise_for_status()
        return resp.json().get("value", [])

    def download_item(self, item_id: str, destination: str | Path) -> Path:
        url = f"https://graph.microsoft.com/v1.0/sites/{self.site_id}/drive/items/{item_id}/content"
        resp = httpx.get(url, headers={"Authorization": f"Bearer {self.access_token}"}, follow_redirects=True, timeout=30.0)
        resp.raise_for_status()
        dest = Path(destination)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(resp.content)
        return dest
