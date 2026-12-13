import os
import requests
import json
from dotenv import load_dotenv
load_dotenv()
def send_message(text):
    webhook_url = os.getenv("FEISHU_WEBHOOK_URL")
    
    if not webhook_url:
        print("错误，未配置 FEISHU_WEBHOOK_URL 环境变量")
        return
        
    headers = {
        "Content-Type": "application/json"
    }
    
    data = {
        "msg_type": "text",
        "content": {
            "text": text
        }
    }
    
    response = requests.post(webhook_url, headers=headers, data=json.dumps(data))
    
    if response.status_code == 200:
        print("消息发送成功")
    else:
        print(f"发送失败，错误代码：{response.status_code}")