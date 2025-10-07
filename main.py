from lxml import etree
import requests
from env import *
import random
from utils import create_sqlite_db

def financial_times_spider():
    data = []
    keys = []
    for url in spider_list["financial_times"]:
        while True:
            try:
                response = requests.get(url, proxies={"https": "http://127.0.0.1:7890"}, verify=False, timeout=3)
                break
            except Exception as e:
                print(e)
                continue
        html = etree.HTML(response.text)
        html = html.xpath('//li[@class="o-teaser-collection__item o-grid-row"]')
        for item in html:
            heading = item.xpath('.//div[@class="o-teaser__heading"]/a/text()')
            href = item.xpath('.//div[@class="o-teaser__heading"]/a/@href')
            standfirst = item.xpath('.//p[@class="o-teaser__standfirst"]/a/text()')
            time = item.xpath('.//time/@datetime')

         
            if heading and standfirst and time and href:
                href = href[0]
                key = href.split('/')[-1]

                if key not in keys:
                    keys.append(key)

                    data.append({
                        "key": key,
                        "data":{
                        "heading": heading[0],
                        "standfirst": standfirst[0],
                        "href": href,
                        "time": time[0]}})
    return data

if __name__ == "__main__":
    data = financial_times_spider()
    conn = create_sqlite_db()
    for item in data:
        conn.execute('INSERT INTO financial_times_db (key, heading, standfirst, href, time) VALUES (?, ?, ?, ?, ?)', (item["key"], item["data"]["heading"], item["data"]["standfirst"], item["data"]["href"], item["data"]["time"]))
    conn.commit()
    conn.close()
    print(len(data))