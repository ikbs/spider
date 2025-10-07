import sqlite3
import os
from env import *
import requests
from datetime import datetime, timedelta, timezone

def create_financial_times_db():
    # 检查是否存在data.db，不存在则创建
    if not os.path.exists(financial_times_db_file_name):
        conn = sqlite3.connect(financial_times_db_file_name)
        conn.execute('CREATE TABLE financial_times_db (key TEXT, heading TEXT, standfirst TEXT, href TEXT, time TEXT)')
    else:
        conn = sqlite3.connect(financial_times_db_file_name)
    return conn

def update_financial_times_db(data):
    conn = create_financial_times_db()
    change_lines = 0
    new_data = []
    for item in data:
        # 检查是否存在
        if conn.execute('SELECT * FROM financial_times_db WHERE key = ?', (item["key"],)).fetchone():
            continue
        else:
            conn.execute('INSERT INTO financial_times_db (key, heading, standfirst, href, time) VALUES (?, ?, ?, ?, ?)', (item["key"], item["data"]["heading"], item["data"]["standfirst"], item["data"]["href"], item["data"]["time"]))
            change_lines += 1
            # 发送telegram通知
            new_data.append(item)
    conn.commit()
    conn.close()
    return change_lines,new_data

def send_telegram_message(data):
    message = f"英国金融时报-更新了{len(data)}条数据"
    for item in data:
        message += f"\n{item['data']['heading']}\n{item['data']['standfirst']}\n{item['data']['href']}\n{item['data']['time']}"
    requests.post(f"https://api.telegram.org/bot{telegram_api_key}/sendMessage",proxies={"https": "http://127.0.0.1:7890"}, json={"chat_id": telegram_chat_id, "text": message})

def write_log(message):
    with open(log_file_name, "a") as f:
        # 设置为东八区
        tz = timezone(timedelta(hours=8))
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}\n")