import requests
from lxml import html
#定义URL
target_url = "https://www.tiobe.com/tiobe-index/"
#发送请求
response = requests.get(target_url)
#打印响应状态码
print("响应状态码:", response.status_code)
#输出响应内容到控制台
#print("响应内容:", response.text)
doc = html.fromstring(response.text)
th_list = doc.xpath("//table[@id='top20']/thead/tr/th/text()")
print(th_list)
tr_list = doc.xpath("//table[@id='top20']/tbody/tr")
for tr in tr_list:
    rank_2026 = tr.xpath("./td[1]/text()")
    rank_2025 = tr.xpath("./td[2]/text()")
    lang = tr.xpath("./td[5]/text()")
    rating = tr.xpath("./td[6]/text()")
    rating_change = tr.xpath("./td[7]/text()")
    print(f"Rank 2026: {rank_2026}, Rank 2025: {rank_2025}, Language: {lang}, Rating: {rating}, Rating Change: {rating_change}")