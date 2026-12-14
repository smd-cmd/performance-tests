from clients.http.client import HTTPClient
from httpx import Response
from typing import TypedDict

class CreateUserRequestDict(TypedDict):
    email: str
    lastName: str
    firstName: str
    middleName: str
    phoneNumber: str

class UsersGatewayHttpClient(HTTPClient):
    def get_user_api(self, user_id: str) -> Response:
        return self.get(f"/api/v1/users/{user_id}")

    def create_user_api(self, request) -> Response:
        return self.post("/api/v1/users", json=request)