import sqlite3
import os


def create_sqlite_db():
    # 检查是否存在data.db，不存在则创建
    if not os.path.exists('data.db'):
        conn = sqlite3.connect('data.db')
        conn.execute('CREATE TABLE financial_times_db (key TEXT, heading TEXT, standfirst TEXT, href TEXT, time TEXT)')
        conn.close()
    else:
        conn = sqlite3.connect('data.db')
    return conn