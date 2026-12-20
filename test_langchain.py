from langchain_config import generate_research_suggestions


def main():

    print("=" * 60)
    print("       LANGCHAIN CONFIGURATION TEST")
    print("=" * 60)

    query = input("\nEnter your research topic: ").strip()

    if not query:
        print("Please enter a research topic.")
        return

    print("\nConnecting to Groq AI...")
    print("Generating research suggestions...\n")

    result = generate_research_suggestions(query)

    print("=" * 60)
    print("             AI RESEARCH RESULTS")
    print("=" * 60)

    print(result)


if __name__ == "__main__":
    main()