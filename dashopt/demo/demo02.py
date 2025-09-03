import requests

url = "http://127.0.0.1:8000/v1/users/sms/code"
data = {
    "phone": "18892689998",
}
resp = requests.post(url=url,json=data).json()
print(resp)