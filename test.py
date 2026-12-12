import asyncio
from crawl4ai import *

import csv
import re

async def main():
async with AsyncWebCrawler() as crawler:
result = await crawler.arun(
url="https://www.yzu.edu.tw/index.php/tw/academics"
)

if result.success:
colleges = [
"工程學院",
"資訊學院",
"管理學院",
"人文社會學院",
"電機通訊學院",
"醫護學院"
]

data = []
current_college = ""

for line in result.markdown.splitlines():
line = line.strip()

if line.startswith("## "):
heading = line.replace("#", "").strip()

current_college = ""
for college in colleges:
if college in heading:
current_college = college
break

elif current_college and line.startswith("- "):
department = line[2:].strip()

department = re.sub(
r'\[([^\]]+)\]\([^)]+\)',
r'\1',
department
)

if department:
data.append([
current_college,
department
])

with open(
"yzu-departments.csv",
"w",
newline="",
encoding="utf-8-sig"
) as file:

writer = csv.writer(file)

writer.writerow(["學院", "科系"])
writer.writerows(data)

print("成功匯出表格！")
print(data)

else:
print("爬取失敗")

if __name__ == "__main__":
asyncio.run(main())


