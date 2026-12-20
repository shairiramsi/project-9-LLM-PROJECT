import os
from dotenv import load_dotenv
from newsapi import NewsApiClient
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv(override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

# Check API keys
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")

if not NEWS_API_KEY:
    raise ValueError("NEWS_API_KEY is missing from .env")

if not GROQ_MODEL:
    raise ValueError("GROQ_MODEL is missing from .env")

# Initialize Groq
groq = ChatGroq(
    api_key=GROQ_API_KEY,
    model=GROQ_MODEL,
    temperature=0.2
)

# Initialize NewsAPI
newsapi = NewsApiClient(api_key=NEWS_API_KEY)


# Fetch news articles
def get_news_articles(query):

    response = newsapi.get_everything(
        q=query,
        language="en",
        sort_by="publishedAt",
        page_size=10
    )

    return response.get("articles", [])


# Format news articles
def summarize_articles(articles):

    summaries = []

    for index, article in enumerate(articles, start=1):

        title = article.get("title") or "Unavailable"
        description = article.get("description") or "Description unavailable"
        source = (article.get("source") or {}).get("name") or "Unknown source"
        published_date = article.get("publishedAt", "")
        url = article.get("url", "")

        summaries.append(
            f"""
Article {index}
Title: {title}
Description: {description}
Source: {source}
Published: {published_date}
URL: {url}
"""
        )

    return "\n\n".join(summaries)


# Get news summary
def get_summary(query):

    articles = get_news_articles(query)

    return summarize_articles(articles)


# AI prompt
template = """
You are an AI assistant helping an equity research analyst.

Analyze the following research query using only the
provided news article information.

Research Query: {query}

News Articles:
{summaries}

Include:

1. Executive Summary
2. Key News Developments
3. Potential Business or Market Implications
4. Risks and Uncertainties
5. Sources and Article Links

Do not invent facts, statistics, or sources.
Clearly identify when information is insufficient.
"""

prompt = PromptTemplate(
    template=template,
    input_variables=["query", "summaries"]
)

# LangChain pipeline
llm_chain = prompt | groq | StrOutputParser()