import smtplib
from email.mime.text import MIMEText
import requests

# --- Cấu hình Email ---
SMTP_SERVER = "mail.seauat.com.vn"
SMTP_PORT = 25
EMAIL_SENDER = "dataops@seauat.com.vn"
EMAIL_RECEIVER = "huy.nq17@seauat.com.vn"

# --- Cấu hình Webex ---
WEBEX_BEARER_TOKEN = "YzY3Y2NjNTMtZGZlNy00NDZiLWI5ZWUtMTRmZTk0YmE5MjdjNWQ3NjhkNTYtYTE1_PF84_fa4207f5-f52a-44fd-835a-14589497a98f"
WEBEX_ROOM_ID = "YOUR_WEBEX_ROOM_ID"
WEBEX_PERSON_EMAIL = "huy.nq17@seabank.com.vn"


# --- Hàm gửi email ---
def send_email(subject, message):
    try:
        msg = MIMEText(message)
        msg["Subject"] = subject
        msg["From"] = EMAIL_SENDER
        msg["To"] = EMAIL_RECEIVER

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            # server.starttls()
            # server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
        print("✅ Email đã được gửi.")
    except Exception as e:
        print("❌ Gửi email thất bại:", e)

# --- Hàm gửi cảnh báo Webex ---
def send_webex_message(message):
    try:
        url = "https://webexapis.com/v1/messages"
        headers = {
            "Authorization": f"Bearer {WEBEX_BEARER_TOKEN}",
            "Content-Type": "application/json"
        }
        payload = {
            # "roomId": WEBEX_ROOM_ID,
            "toPersonEmail": WEBEX_PERSON_EMAIL,
            "text": message
        }
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            print("✅ Webex message đã được gửi.")
        else:
            print("❌ Gửi Webex thất bại:", response.status_code, response.text)
    except Exception as e:
        print("❌ Lỗi Webex:", e)

