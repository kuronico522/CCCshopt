"""
login_test.py
登录功能测试
pip install request
"""
import requests

url = "http://127.0.0.1:8000/v1/users/login"
data ={
    "username":"wuhuahua",
    "password":"123456"
}
resp = requests.post(url=url,json=data).text
print(resp)