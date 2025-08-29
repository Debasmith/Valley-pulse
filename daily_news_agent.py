from parallel import Parallel
from parallel_config import PARALLEL_API_KEY
import datetime

def fetch_silicon_valley_news():
    client = Parallel(api_key=PARALLEL_API_KEY)
    today = datetime.date.today()
    prompt = (
        f"Curate all of the most important Silicon Valley tech, AI, or startup news stories for {today}."
        " Format as a newsletter HTML body for founders and VCs:"
        " - Each story: a bold emoji headline (max 12 words),"
        "   then a 1-2 sentence summary in italics."
        " - Do NOT include source links in the headline or summary."
        " - Add a <strong>Sources</strong> section at the end, numbered, with the topic and URL (plain text, not a hyperlink)."
        " Output only the HTML body content."
    )
    response = client.task_run.execute(
        input=prompt,
        processor="base"
    )
    # Extract the clean HTML content for the digest
    if hasattr(response.output, "parsed") and isinstance(response.output.parsed, dict):
        newsletter_html = response.output.parsed.get("output", "")
    elif hasattr(response.output, "content") and isinstance(response.output.content, dict):
        newsletter_html = response.output.content.get("output", "")
    elif hasattr(response.output, "parsed"):
        newsletter_html = str(response.output.parsed)
    else:
        newsletter_html = str(response.output)

    with open("daily_digest.html", "w", encoding="utf-8") as f:
        f.write(newsletter_html)
    return "daily_digest.html"
