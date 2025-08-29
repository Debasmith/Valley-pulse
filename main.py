import datetime
from daily_news_agent import fetch_silicon_valley_news
from yc_weekly_agent import fetch_yc_weekly
from email_sender import send_newsletter

def build_newsletter_html():
    with open("newsletter_template.html", encoding="utf-8") as tplfile:
        template = tplfile.read()
    with open("daily_digest.html", encoding="utf-8") as dfile:
        daily_content = dfile.read()
    try:
        with open("yc_weekly.html", encoding="utf-8") as yfile:
            yc_content = yfile.read()
    except FileNotFoundError:
        yc_content = "<div><strong>YC Updates:</strong> <em>No YC update this week.</em></div>"

    merged_newsletter = template.replace("{{BODY}}", 
        f'<div>{daily_content}</div><div style="margin-top: 32px;">{yc_content}</div>'
    )
    with open("newsletter.html", "w", encoding="utf-8") as f:
        f.write(merged_newsletter)
    return "newsletter.html"

def main():
    fetch_silicon_valley_news()
    today = datetime.date.today()
    # Run YC update only on Sundays; remove this check to always fetch
    if today.weekday() == 6:
        fetch_yc_weekly()
    newsletter = build_newsletter_html()
    send_newsletter(newsletter)

if __name__ == "__main__":
    main()
