import smtplib
from email.message import EmailMessage
from parallel_config import SMTP_EMAIL, SMTP_PASSWORD, RECIPIENT_EMAIL

def send_newsletter(newsletter_html_file):
    with open(newsletter_html_file, "r", encoding="utf-8", errors="replace") as f:
        html_content = f.read()
    msg = EmailMessage()
    msg["Subject"] = "Your Silicon Valley + YC Digest"
    msg["From"] = SMTP_EMAIL
    msg["To"] = RECIPIENT_EMAIL
    msg.set_content("This newsletter requires an HTML-capable email reader.", subtype='plain')
    msg.add_alternative(html_content, subtype='html')
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(SMTP_EMAIL, SMTP_PASSWORD)
        smtp.send_message(msg)
    print(f"Sent newsletter to {RECIPIENT_EMAIL}")
