# news_chatbot.py
import streamlit as st
from duckduckgo_search import DDGS
from newspaper import Article
from transformers import pipeline
from textblob import TextBlob
import re

# Load summarizer
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

# Greeting responses
greetings = ["hi", "hello", "hey", "how are you"]

# Helper: Fix typos
def correct_name(name):
    blob = TextBlob(name)
    return str(blob.correct())

# Helper: Search News URLs
def search_news_links(company_name, max_results=5):
    with DDGS() as ddgs:
        results = ddgs.text(f"{company_name} latest news", max_results=max_results)
        return [r['href'] for r in results if 'href' in r]
    
def extract_company_name(text):
    # Extract last noun-like part of the sentence
    match = re.search(r"(?:about|on|of|for)?\s*([A-Za-z0-9\s&]+)$", text)
    if match:
        name = match.group(1).strip()
    else:
        name = text.strip()
    return correct_name(name)

# Helper: Scrape and Summarize
def get_news_summary(url):
    try:
        article = Article(url)
        article.download()
        article.parse()
        article.nlp()
        summary = summarizer(article.text, max_length=150, min_length=30, do_sample=False)[0]['summary_text']
        return article.title, summary, url
    except:
        return None, None, url

# Streamlit UI
st.title("NewsRadar ChatBot")
user_input = st.text_input("Ask me about any company or just chat ")

style = st.selectbox("Choose Output Style", ["Formal Summary", "Casual Talk", "Bullet Points"])

if user_input:
    low_input = user_input.lower()

    if any(greet in low_input for greet in greetings):
        st.write("Hey there! Ask me about any company you'd like to know the latest news on.")
    
    elif "your name" in low_input:
        st.info("I'm NewsRadar, your real-time news assistant!")

    elif "who made you" in low_input:
        st.info("I was built using open-source AI tools at a hackathon!")
    elif "news" in low_input or any(word in low_input for word in ["update", "latest", "company"]):
        st.write("Searching for fresh news...")

        # Try fixing typos
        fixed_name = extract_company_name(user_input)
        links = search_news_links(fixed_name)

        if not links:
            st.write("Couldn't find news. Please check the company name.")
        else:
            for link in links:
                title, summary, url = get_news_summary(link)
                if not summary:
                    continue
                if style == "Formal Summary":
                    st.write(f"**{title}**\n\n{summary}\n[Read more]({url})")
                elif style == "Casual Talk":
                    st.write(f"Guess what? \"{title}\" just happened! Here's a quick lowdown:\n\n{summary}\n [Click here to read more]({url})")
                elif style == "Bullet Points":
                    st.write(f"🔸**{title}**\n- {summary}\n📎 [Read Source]({url})")
    
    else:
        st.write("Hmm... I didn’t get that. Try asking about a company like 'Tell me news about Microsoft'.")