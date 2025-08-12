import argparse
from datetime import datetime
from alert import send_email, send_webex_message

# --- Cấu hình ---
WEBEX_BEARER_TOKEN = "YOUR_WEBEX_BEARER_TOKEN"
WEBEX_PERSON_EMAIL = "nguoinhan@example.com"

SMTP_SERVER = "smtp.yourdomain.com"
SMTP_PORT = 25
EMAIL_SENDER = "alert@yourdomain.com"
EMAIL_RECEIVER = "admin@example.com"


now = datetime.now()
# Format it as 'DD-MMM-YYYY' (e.g., 08-MAY-2025)
date_now_formatted = now.strftime('%d-%b-%Y %H:%M:%S').upper()


# --- Main ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gửi cảnh báo hệ thống quan n8n")
    parser.add_argument("-wn", "--workflow_name", required=True, help="Tên Workflow n8n")
    parser.add_argument("-sc", "--status_code", required=True, help="Mã lỗi")
    parser.add_argument("-s", "--status", required=True, help="Trạng thái")
    parser.add_argument("-m", "--message", required=False, help="Thông báo chi tiết")

    args = parser.parse_args()

    # Soạn nội dung cảnh báo
    message = (
        f"n8n Job {args.workflow_name} xuất hiện lỗi - Time: {date_now_formatted} \n"
        f"Code: {'' if args.status_code == 'null' else args.status_code} - {'' if args.status == 'null' else args.status} \n"
        f"Error Detail: {args.message}"
    )

    # Nội dung của Email
    subject = f"[n8n] {args.workflow_name} Error | {date_now_formatted}"

    # Gửi thông báo
    send_email(subject, message)
    send_webex_message(message)
