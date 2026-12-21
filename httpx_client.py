# import httpx
# import time
#
#
# create_user_payload = {
#     "email": f"user.{time.time()}@example.com",
#     "lastName": "string",
#     "firstName": "string",
#     "middleName": "string",
#     "phoneNumber": "string"
# }
# create_user_response = httpx.post("http://localhost:8003/api/v1/users", json=create_user_payload)
# create_user_response_data = create_user_response.json()
from asyncio import timeout

import httpx
import time

# from httpx_example import headers

client = httpx.Client(base_url="http://localhost:8003",
                      timeout=1000,
                      headers={"AuthorizationV2": "Bearer ..."}
)

create_user_payload = {
    "email": f"user.{time.time()}@example.com",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string",
    "phoneNumber": "string"
}
response = client.post("/api/v1/users", json=create_user_payload)
# create_user_response_data = create_user_response.json()
print(response.text)
print(response.request.headers)