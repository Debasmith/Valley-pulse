from parallel import Parallel
from parallel_config import PARALLEL_API_KEY
import datetime

def fetch_yc_weekly():
    client = Parallel(api_key=PARALLEL_API_KEY)
    today = datetime.date.today()
    prompt = (
        f"Summarize the most important Y Combinator updates for this week ending on {today}."
        " Format as HTML for a newsletter body:"
        " - Up to 3 short, bold emoji headlines about major funding, Demo Day news, or big portfolio announcements."
        " - Each headline followed by a 1-sentence insight in italics."
        " - If there are no major updates, include a single bullet 'No major updates this week.'"
        " - List sources at the end as a numbered plain text list (not hyperlinks)."
        " Output only the HTML body content."
    )
    response = client.task_run.execute(
        input=prompt,
        processor="base"
    )
    if hasattr(response.output, "parsed") and isinstance(response.output.parsed, dict):
        newsletter_html = response.output.parsed.get("output", "")
    elif hasattr(response.output, "content") and isinstance(response.output.content, dict):
        newsletter_html = response.output.content.get("output", "")
    elif hasattr(response.output, "parsed"):
        newsletter_html = str(response.output.parsed)
    else:
        newsletter_html = str(response.output)

    with open("yc_weekly.html", "w", encoding="utf-8") as f:
        f.write(newsletter_html)
    return "yc_weekly.html"
