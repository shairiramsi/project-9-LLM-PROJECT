import streamlit as st

from langchain_config import llm_chain, get_summary


# Page configuration
st.set_page_config(
    page_title="Equity Research News Tool",
    page_icon="📊",
    layout="wide"
)


# Application heading
st.title("📊 Equity Research News Tool")

st.write(
    "Retrieve and summarize recent news using Groq AI, "
    "LangChain and NewsAPI."
)


# Research query
query = st.text_input(
    "Research Query",
    placeholder="Enter a company, industry, or market topic"
)


# Get News button
if st.button("🔍 Get News"):

    if query.strip():

        try:

            # Retrieve news
            with st.spinner("Retrieving news articles..."):

                summaries = get_summary(query)

            if summaries:

                # Generate AI summary
                with st.spinner("Generating news summary..."):

                    response = llm_chain.invoke({
                        "query": query,
                        "summaries": summaries
                    })

                st.success("Research analysis completed!")

                st.subheader("📋 News Summary")

                st.markdown(response)

                # Display retrieved articles
                with st.expander("View Retrieved Articles"):

                    st.text(summaries)

                # Download report
                st.download_button(
                    label="Download Research Report",
                    data=response,
                    file_name="research_report.txt",
                    mime="text/plain"
                )

            else:

                st.warning("No relevant news articles found.")

        except Exception as error:

            st.error(
                "Unable to complete the request. "
                "Check API keys, model availability, "
                "API limits and internet connection."
            )

            st.caption(f"Technical details: {error}")

    else:

        st.warning("Please enter a research query.")


# Footer
st.divider()

st.caption(
    "AI Equity Research News Tool | "
    "Powered by Groq, LangChain and NewsAPI"
)