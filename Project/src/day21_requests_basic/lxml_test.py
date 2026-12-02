from lxml import html
with open('T:/VSCode/Windows_VSCode/Python/Project/src/day21_requests_basic/tiobe-index.html', 'r', encoding="UTF-8") as f:
    content = f.read()
#解析HTML内容
tree = html.fromstring(content)
#使用XPath提取数据
tr_list = tree.xpath('//table[@class="table table-striped table-top20"]/tbody/tr')
th_list = tree.xpath('//table[@class="table table-striped table-top20"]/thead/tr/th//text()')
print("总共提取到的行数:", len(tr_list))
print("\n")
#输出提取的数据
print("表头:", th_list)
print("\n")
print("表格内容:")
for tr in tr_list:
    rank = tr.xpath('./td[2]//text()')
    lang = tr.xpath('./td[5]//text()')
    rating = tr.xpath('./td[6]//text()')
    print(rank, lang, rating)