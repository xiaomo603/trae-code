import http.client

# 测试注册接口（发送 null 作为邮箱）
print("Testing register with null email...")
conn = http.client.HTTPConnection("localhost", 8001)
payload = '{"username": "111", "password": "123", "email": null}'
headers = {'Content-Type': 'application/json'}
conn.request("POST", "/register", payload, headers)
res = conn.getresponse()
data = res.read()
print(f"Status: {res.status}")
print(f"Response: {data.decode('utf-8')}")

# 测试注册接口（发送空字符串作为邮箱）
print("\nTesting register with empty string email...")
conn = http.client.HTTPConnection("localhost", 8001)
payload = '{"username": "222", "password": "123", "email": ""}'
headers = {'Content-Type': 'application/json'}
conn.request("POST", "/register", payload, headers)
res = conn.getresponse()
data = res.read()
print(f"Status: {res.status}")
print(f"Response: {data.decode('utf-8')}")
