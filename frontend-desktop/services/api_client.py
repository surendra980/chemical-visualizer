import requests
import base64
from typing import Optional, Dict, Any


class APIClient:
    def __init__(self, base_url: str = "http://localhost:8000/api"):
        self.base_url = base_url
        self.username: Optional[str] = None
        self.password: Optional[str] = None
        self.session = requests.Session()

    def _get_auth_header(self) -> Dict[str, str]:
        if self.username and self.password:
            credentials = base64.b64encode(
                f"{self.username}:{self.password}".encode()
            ).decode()
            return {"Authorization": f"Basic {credentials}"}
        return {}

    def register(self, username: str, password: str, email: str = "") -> Dict[str, Any]:
        response = self.session.post(
            f"{self.base_url}/auth/register/",
            json={"username": username, "password": password, "email": email}
        )
        response.raise_for_status()
        return response.json()

    def login(self, username: str, password: str) -> Dict[str, Any]:
        self.username = username
        self.password = password
        
        response = self.session.post(
            f"{self.base_url}/auth/login/",
            json={"username": username, "password": password},
            headers=self._get_auth_header()
        )
        response.raise_for_status()
        return response.json()

    def get_current_user(self) -> Dict[str, Any]:
        response = self.session.get(
            f"{self.base_url}/auth/me/",
            headers=self._get_auth_header()
        )
        response.raise_for_status()
        return response.json()

    def upload_dataset(self, file_path: str) -> Dict[str, Any]:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = self.session.post(
                f"{self.base_url}/datasets/upload/",
                files=files,
                headers=self._get_auth_header()
            )
        response.raise_for_status()
        return response.json()

    def get_dataset_history(self) -> list:
        response = self.session.get(
            f"{self.base_url}/datasets/history/",
            headers=self._get_auth_header()
        )
        response.raise_for_status()
        return response.json()

    def get_dataset(self, dataset_id: int) -> Dict[str, Any]:
        response = self.session.get(
            f"{self.base_url}/datasets/{dataset_id}/",
            headers=self._get_auth_header()
        )
        response.raise_for_status()
        return response.json()

    def download_pdf(self, dataset_id: int, save_path: str):
        response = self.session.get(
            f"{self.base_url}/datasets/{dataset_id}/download_pdf/",
            headers=self._get_auth_header(),
            stream=True
        )
        response.raise_for_status()
        
        with open(save_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
