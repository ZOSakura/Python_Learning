import requests
#定义URL
target_url = "https://www.tiobe.com/tiobe-index/"
#发送请求
response = requests.get(target_url)
#打印响应状态码
print("响应状态码:", response.status_code)
#输出响应内容到控制台
print("响应内容:", response.text)
