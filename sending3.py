import smtplib
from dotenv import load_dotenv

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
import json
from jinja2 import Template

load_dotenv()

template_str = open("D:\\Modul3_Level2\\Final_project\\poster_templates\\html_templates\\poster.html", "r", encoding="utf-8").read()
template = Template(template_str)

def load_user(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        print("Không có file JSON")
        return[]

receiver_data = load_user("D:\\Modul3_Level2\\Final_project\\club_data.json")


sender = os.getenv("FROM_EMAIL")
password = os.getenv("APP_PASSWORD")
subject = os.getenv("SUBJECT")

# Convert single dict to list if needed
if isinstance(receiver_data, dict):
    receiver_data = [receiver_data]

if receiver_data:
    for load_data in receiver_data:
        # Normalize data keys to match the template variables
        context = dict(load_data)  # shallow copy



        email_html_content = template.render(**context)
        receiver = load_data.get("email") or load_data.get("parent_email")
        if not receiver:
            print("⚠ Bỏ qua: bản ghi thiếu địa chỉ email, tiếp tục.")
            continue

        msg = MIMEMultipart("alternative")
        msg['Subject'] = subject
        msg['From'] = sender
        msg['To'] = receiver

        part_html = MIMEText(email_html_content, "html", "utf-8")
        msg.attach(part_html)

        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(sender, password)
                server.sendmail(sender, receiver, msg.as_string())
                print(f"✅ Gửi email thành công đến: {receiver}")
        except Exception as e:
            print(f"❌ Không thể gửi email đến {receiver}: {e}")
else:
    print("Không có dữ liệu người nhận để gửi email")