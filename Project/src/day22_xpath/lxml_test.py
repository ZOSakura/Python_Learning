from lxml import html
with open('T:/VSCode/Windows_VSCode/Python/Project/src/day21_requests_basic/tiobe-index.html', 'r', encoding="UTF-8") as f:
    content = f.read()
#解析HTML内容
tree = html.fromstring(content)
#使用XPath提取数据
#/是绝对路径，表示从根节点开始查找
#//是从当前节点开始查找所有符合条件的节点
#[@id="top20"]是属性选择器，表示选择id属性为top20的table标签下的tbody下的tr标签
tr_list = tree.xpath('//table[@id="top20"]/tbody/tr') #全部tr标签
#[@class="table table-striped table-top20"]是属性选择器，表示选择class属性为table table-striped table-top20的table标签下的tbody下的tr标签
th_list = tree.xpath('//table[@class="table table-striped table-top20"]/thead/tr/th//text()') #全部th标签下的文本内容
print("总共提取到的行数:", len(tr_list))
#输出提取的数据
print("表头:", th_list)
print("表格内容:")
#td[n]表示选择第n个td标签, //text()表示选择td标签下的所有文本内容(n是从1开始计数的)
#如果使用td[last()], 表示选择最后一个td标签, [last()-1]表示选择倒数第二个td标签, 也就是方括号中可以进行算术运算
for tr in tr_list:
    rank = tr.xpath('./td[2]//text()')
    lang = tr.xpath('./td[5]//text()')
    rating = tr.xpath('./td[6]//text()')
    print(rank, lang, rating)