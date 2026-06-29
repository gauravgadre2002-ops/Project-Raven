import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

def summarize_text(text):

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
    Summarize this YouTube transcript.

    Rules:
    - 5 bullet points maximum
    - Ignore sponsor sections
    - Focus on major announcements/news
    - Make it easy to read

    Transcript:
    {text}
    """

    response = model.generate_content(prompt)

    return response.text