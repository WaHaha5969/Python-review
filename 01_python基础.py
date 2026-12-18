"""
假设你需要开发一个简单的接口测试信息录入程序。

用户输入：
- 接口名称。
- 请求方法。
- 接口地址。
- 预期状态码。
- 最大响应时间。

"""
api_name = input("请输入接口名称：")

request_method = input("请输入请求方式：")
if request_method.upper() != "GET" and request_method.upper() != "POST" and request_method.upper() != "PUT" and request_method.upper() != "DELETE":
      print("请求方式不合法")
else:
      print("请求方式合法")

api_address = input("请输入接口地址：")
#
code = int(input("请输入状态码："))
print(type(code))
if code < 100 or code > 599:
      print("状态码不合法")
else:
      print("状态码合法")

max_response_time = float(input("请输入最大响应时间："))
print(type(max_response_time))
if max_response_time <= 0:
      print("----响应时间不合法----")
else:
      print("----响应时间合法----")


print("=====接口测试结果=====")
print(f"接口名称是{api_name}")
print(f"请求方式是{request_method}")
print(f"接口地址是{api_address}")
print(f"状态码是{code}")
print(f"接口的最大响应时间是{max_response_time}s")
print("======================")

