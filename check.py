import os
import requests
from datetime import date, timedelta

KEYWORD = os.environ.get("KEYWORD", "doomsday").lower()
TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
START = date(2026, 12, 29)
DAYS_TO_CHECK = 7
STATE_FILE = "state.txt"
HEADERS = {"User-Agent": "Mozilla/5.0"}


def send(msg):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": msg},
        timeout=30,
    )


def main():
    if os.path.exists(STATE_FILE):
        print("Already notified")
        return

    for i in range(DAYS_TO_CHECK):
        d = START + timedelta(days=i)
        url = f"https://egy.voxcinemas.com/showtimes?d={d.strftime('%Y%m%d')}"
        try:
            r = requests.get(url, headers=HEADERS, timeout=30)
            r.raise_for_status()
        except Exception as e:
            print("Error:", url, e)
            continue

        if KEYWORD in r.text.lower():
            send(f"🎟️ التذاكر نزلت! يوم {d}\n{url}")
            with open(STATE_FILE, "w") as f:
                f.write("notified")
            print("Notified for", d)
            return

    print("Not found yet")


if __name__ == "__main__":
    main()
