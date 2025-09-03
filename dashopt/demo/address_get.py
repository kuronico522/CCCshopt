"""
    查询收货地址测试
"""
import requests

url = "http://127.0.0.1:8000/v1/users/wuhuahua/address"
headers = {
    "authorization": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9."
                     "eyJleHAiOjE3NTYxOTUxNDQuMjk3NzI4MywidXNlcm5hbWUiOiJ3dWh1YWh1YSJ9."
                     "QydnuKu38XWjqo3SUBNC9X35nZ8CoWeqI2UOMqPe_7g",
}
resp = requests.get(url=url, headers=headers).json()
print(resp)
