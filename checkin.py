#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""野菜部落每日自动签到脚本"""

import http.client
import json
import datetime

EMAIL = "9215808@qq.com"
HOST = "www.yecaibuluo.com"
API_PATH = "/checkin/api/check"


def checkin():
    today = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{today}] 开始签到，邮箱: {EMAIL}")

    payload = json.dumps({"email": EMAIL, "code": ""})

    conn = http.client.HTTPSConnection(HOST, timeout=15)
    conn.request(
        "POST",
        API_PATH,
        body=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Origin": "https://www.yecaibuluo.com",
            "Referer": "https://www.yecaibuluo.com/checkin/",
        },
    )
    resp = conn.getresponse()
    body = resp.read().decode("utf-8", errors="ignore")
    print(f"HTTP: {resp.status}")
    print(f"Response: {body}")

    data = json.loads(body)
    if data.get("success"):
        print(f"[OK] {data.get('message', '')}")
    else:
        print(f"[INFO] {data.get('message', '')}")

    conn.close()


if __name__ == "__main__":
    checkin()
