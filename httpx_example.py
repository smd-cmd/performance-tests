from email import header
from urllib import response

import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/todos/1")

print(response.status_code)
print(response.text)

data = {
    "title": "новая задача",
    "completed": False,
    "userId": 1
}

response =  httpx.post("https://jsonplaceholder.typicode.com/todos")

print(response.status_code)
print(response.json())

headers = {"Authorization": "Bearer my_secret_token"}
response = httpx.get("https://httpbin.org/get", headers=headers)

print(response.status_code)
print(response.request.headers)
print(response.headers)
print(response.json())

params = {"userId": 1}
response = httpx.get("https://jsonplaceholder.typicode.com/todos", params=params)

print(response.request.url, response.request.url.query)
print(response.status_code)
print(response.json())

files = {"file": ("examole.txt", open("example.txt", "rb"))}
response = httpx.post("https://httpbin.org/post", files=files)

print(response.status_code)
print(response.json())

with httpx.Client() as client:
    response1 = client.get("https://jsonplaceholder.typicode.com/todos/1")
    response2 = client.get("https://jsonplaceholder.typicode.com/todos/2")

print(response1.json())
print(response2.json())

client = httpx.Client(
    base_url = "https://jsonplaceholder.typicode.com",
    headers = {"Authorization": "Bearer my_secret_token"}
)

response1 = client.get("/todos/1")
response2 = client.get("/todos/2")

print(response1.json())
print(response2.json())


try:
    response = httpx.get("https://jsonplaceholder.typicode.com/invalid-url")
    print(response.status_code)
    response.raise_for_status()
except httpx.HTTPStatusError as e:
    print("Ошибка запроса: {e}")


try:
    response = httpx.get("https://httpbin.org/delay/5", timeout=2)
except httpx.ReadTimeout as e:
    print("Запрос превысил лимит времени")