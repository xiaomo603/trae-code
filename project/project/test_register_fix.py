import http.client

# 测试注册接口（不提供邮箱）
print("Testing register without email...")
conn = http.client.HTTPConnection("localhost", 8001)
payload = '{"username": "111", "password": "123", "email": ""}'
headers = {'Content-Type': 'application/json'}
conn.request("POST", "/register", payload, headers)
res = conn.getresponse()
data = res.read()
print(f"Status: {res.status}")
print(f"Response: {data.decode('utf-8')}")

# 测试注册接口（提供邮箱）
print("\nTesting register with email...")
conn = http.client.HTTPConnection("localhost", 8001)
payload = '{"username": "testuser4", "password": "123", "email": "test4@example.com"}'
headers = {'Content-Type': 'application/json'}
conn.request("POST", "/register", payload, headers)
res = conn.getresponse()
data = res.read()
print(f"Status: {res.status}")
print(f"Response: {data.decode('utf-8')}")
