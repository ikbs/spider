import sqlite3
import os


def create_financial_times_db():
    # 检查是否存在data.db，不存在则创建
    if not os.path.exists('data.db'):
        conn = sqlite3.connect('data.db')
        conn.execute('CREATE TABLE financial_times_db (key TEXT, heading TEXT, standfirst TEXT, href TEXT, time TEXT)')
        conn.close()
    else:
        conn = sqlite3.connect('data.db')
    return conn

def update_financial_times_db(data):
    conn = create_financial_times_db()
    change_lines = 0
    for item in data:
        # 检查是否存在
        if conn.execute('SELECT * FROM financial_times_db WHERE key = ?', (item["key"],)).fetchone():
            continue
        else:
            conn.execute('INSERT INTO financial_times_db (key, heading, standfirst, href, time) VALUES (?, ?, ?, ?, ?)', (item["key"], item["data"]["heading"], item["data"]["standfirst"], item["data"]["href"], item["data"]["time"]))
            change_lines += 1
            # 发送telegram通知
    conn.commit()
    conn.close()
    return change_lines