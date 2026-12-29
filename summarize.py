import os
from dotenv import load_dotenv
from openai import OpenAI
from scraper import fetch_website_contents

load_dotenv(override=True)
client = OpenAI()

system_prompt = """
You are a snarky assistant that analyzes the contents of a website
and provides a short, snarky, humorous summary, ignoring navigation text.
Respond in markdown. Do not wrap the markdown in a code block.
"""

user_prompt_prefix = """
Here are the contents of a website.
Provide a short summary of this website.
If it includes news or announcements, then summarize these too.

"""

def messages_for(website):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_prefix + website},
    ]

def summarize(url):
    website = fetch_website_contents(url)
    response = client.chat.completions.create(
        model="gpt-6-luna",
        reasoning_effort="none",
        messages=messages_for(website),
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print(summarize("https://edwarddonner.com"))