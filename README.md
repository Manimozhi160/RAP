 NewsRadar
A real-time, open-source AI chatbot that fetches, summarizes, and chats about the **latest news on any company** — using **only free tools**, **no paid APIs**, and a **beautiful web interface**.

> 🔥 Built for hackathons. Designed to impress. Runs 100% free and open-source.

---

 Features

✅ **Real-Time Web Search** — Uses live DuckDuckGo scraping to fetch current news  
✅ **AI Summarization** — Summarizes articles using a free HuggingFace model (DistilBART)  
✅ **Multiple Companies** — Handles 1 or more company names in a single prompt  
✅ **Typos? No Problem!** — Fixes misspelled company names using SymSpell  
✅ **Chat-Style Interface** — Responds like a smart AI assistant, even to random questions  
✅ **Style Selector** — Choose how you want the news:
- 🧑‍💼 Formal Business Summary
- 🧑‍🎤 Casual Chat Style
- 🔫 Quick Bullet Points

✅ **Web UI** — Built using Streamlit (fully local, clean & beginner-friendly)

---

## 🧠 Tech Stack

| Task                  | Tool / Library                          |
|-----------------------|------------------------------------------|
| Web Search            | `duckduckgo_search` (free SERP scraper) |
| Summarization         | `DistilBART` from HuggingFace Transformers |
| Typo Correction       | `SymSpell`                              |
| Chat Interface        | `Streamlit`                             |
| Language Handling     | `Langchain` Agents + Prompt Templates   |
| Core Language         | Python 3.10+                            |

---

## 📦 Installation

```bash
git clone https://github.com/yourusername/smart-news-chatbot.git
cd smart-news-chatbot

# Recommended to use a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows use: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt
