from lxml import etree
import requests
from env import *
import random
from utils import *



def financial_times_spider():
    data = []
    keys = []
    for url in spider_list["financial_times"]:
        while True:
            try:
                # 设置useraget  
                headers = {
                    "User-Agent": random.choice(user_agents)
                }
                response = requests.get(url, headers=headers, proxies={"https": "http://127.0.0.1:7890"}, verify=False, timeout=3)
                if response:
                    break
                else:
                    continue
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
                href = "https://www.ft.com/" + href[0]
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
    change_lines,new_data = update_financial_times_db(data)
    send_telegram_message(new_data)
    write_log(f"更新了{change_lines}条数据")