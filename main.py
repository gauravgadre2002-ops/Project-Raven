from youtube import get_latest_video
from transcript import get_transcript
from llm import summarize_text
from telegram_bot import send_telegram


title, video_id = get_latest_video()

text = get_transcript(video_id)

text = text[:12000]

summary = summarize_text(text)

message = f"""
🚨 New AI Video

Title: {title}

Summary:

{summary}
"""

send_telegram(message)

print("Sent to Telegram successfully")