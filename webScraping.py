import os

from dotenv import load_dotenv
from google import genai

from scraper import scrape_website

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def analyze_website(url: str, user_prompt: str):

    # Step 1: Scrape website
    website_content = scrape_website(url)

    # Step 2: Prepare AI prompt
    prompt = f"""
    You are an AI website analyzer.

    Website content:
    {website_content}

    User question:
    {user_prompt}

    Answer based only on the website content.
    If information is unavailable, say so.
    """

    # Step 3: Call Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite", contents=prompt
    )

    return response.text


# User input
url = input("Enter website URL: https://www.santanuswain.com/ ")

user_prompt = input("What do you want to know about this website? ")

# Execute
result = analyze_website(url, user_prompt)

print("\nAI ANALYSIS:")
print(result)
