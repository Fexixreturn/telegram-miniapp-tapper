#!/usr/bin/env python3
"""Бот-запускатель Mini App «тапалка» (@tapalabot).
/start → приветствие + кнопка открыть тапалку внутри Telegram.
Реф-ссылка t.me/tapalabot?start=ref_<id> — приглашённых считаем (демо-лог).
"""
import os
import time

import requests

TOKEN = open(os.path.join(os.path.dirname(__file__), ".bottoken")).read().strip()
API = f"https://api.telegram.org/bot{TOKEN}"
APP_URL = "https://fenix-tapper-az41.surge.sh"
REFLOG = "/root/tapper_bot/refs.log"


def send(chat_id, text, kb=None):
    data = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
    if kb:
        data["reply_markup"] = kb
    requests.post(f"{API}/sendMessage", json=data, timeout=20)


def main():
    print("tapper launcher up.")
    offset = None
    while True:
        try:
            r = requests.get(f"{API}/getUpdates",
                             params={"timeout": 50, "offset": offset}, timeout=60).json()
            for u in r.get("result", []):
                offset = u["update_id"] + 1
                m = u.get("message")
                if not m:
                    continue
                chat_id = m["chat"]["id"]
                text = m.get("text", "")
                if text.startswith("/start"):
                    parts = text.split(maxsplit=1)
                    if len(parts) > 1 and parts[1].startswith("ref_"):
                        with open(REFLOG, "a") as f:
                            f.write(f"{time.strftime('%F %T')} {chat_id} <- {parts[1]}\n")
                    kb = {"inline_keyboard": [[
                        {"text": "🎮 Открыть тапалку", "web_app": {"url": APP_URL}}]]}
                    send(chat_id,
                         "🪙 <b>Fenix Tap</b> — тапай, выполняй задания, зови друзей!\n\n"
                         "Жми кнопку 👇 (откроется прямо в Telegram)\n\n"
                         "<i>Это демо Telegram Mini App. Сделаю такое под ваш проект — "
                         "боты, мини-приложения, оплата USDT.</i>", kb)
                else:
                    send(chat_id, "Жми /start — откроется тапалка 🎮")
        except Exception as e:
            print("loop err", str(e)[:60])
            time.sleep(3)


if __name__ == "__main__":
    main()
