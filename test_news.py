from src.news_fetcher import fetch_news, clean_news, save_news


def main():

    print("=" * 60)
    print("       AI NEWS RESEARCH ASSISTANT")
    print("             NEWS COLLECTION")
    print("=" * 60)

    topic = input("\nEnter a news topic: ").strip()

    if not topic:
        print("Please enter a valid topic.")
        return

    print(f"\nFetching news about: {topic}")

    news_df = fetch_news(
        topic=topic,
        language="en",
        page_size=50
    )

    if news_df.empty:
        print("No news found. Check your API key or search topic.")
        return

    news_df = clean_news(news_df)

    print("\nNews collection completed!")

    print("\nTotal articles:", len(news_df))

    print("\nCollected News:")

    print(
        news_df[
            ["source", "title", "published_at"]
        ].head(10).to_string(index=False)
    )

    save_news(news_df)

    print("\nPhase 2 test completed successfully!")


if __name__ == "__main__":
    main()