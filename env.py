spider_list = {
    "financial_times": [
    "https://www.ft.com/chinese-politics-policy",
    "https://www.ft.com/chinese-economy",
    "https://www.ft.com/chinese-business-finance",
    "https://www.ft.com/chinese-trade"
    ]
}
proxy_list = [
    "http://127.0.0.1:7890"
]

financial_times_db_file_name = "fn.db"
telegram_api_key = ""
telegram_chat_id = ""

headers = {
         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",  # 从 env.py 复制
         "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",  # 模拟浏览器 Accept
         "Accept-Language": "en-US,en;q=0.5"  # 可选，模拟语言
     }

log_file_name = "./logs.txt"
proxies = {
    "https": "http://127.0.0.1:7890"
}