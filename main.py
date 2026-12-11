import os
import streamlit as st
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

st.set_page_config(page_title="Multi-Step LLM Chain", page_icon="🔗", layout="wide")

st.title("🔗 Multi-Step LLM Chain")
st.caption("Turn one topic into a polished article through four connected LLM steps.")

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("GOOGLE_API_KEY is missing. Add it to your .env file.")
    st.code("GOOGLE_API_KEY=your_gemini_api_key")
    st.stop()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key,
    temperature=0.4,
)
parser = StrOutputParser()

# STEP 1: Create an outline.
outline_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert content planner. Create a clear, logical outline."),
    ("human", "Create a useful article outline about: {topic}\nTarget audience: {audience}\nNumber of sections: {sections}")
])
outline_chain = outline_prompt | llm | parser

# STEP 2: Write a first draft using the outline from step 1.
draft_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a clear and engaging writer. Follow the supplied outline."),
    ("human", "Topic: {topic}\nAudience: {audience}\nOutline:\n{outline}\n\nWrite the complete first draft.")
])
draft_chain = draft_prompt | llm | parser

# STEP 3: Review the draft and identify improvements.
review_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a strict but constructive editor. Review content for accuracy, clarity, structure, repetition, and missing details."),
    ("human", "Review this article about {topic}:\n\n{draft}\n\nGive specific improvements. Do not rewrite the whole article.")
])
review_chain = review_prompt | llm | parser

# STEP 4: Produce the final version using the review.
final_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a professional editor. Produce the final polished article. Apply useful feedback while preserving the original meaning."),
    ("human", "Topic: {topic}\nAudience: {audience}\nOriginal draft:\n{draft}\n\nEditor's review:\n{review}\n\nWrite the final article with a suitable title and headings.")
])
final_chain = final_prompt | llm | parser

# LCEL chain: each assign() adds the output of one step to the data
# passed to the next step. Earlier outputs remain available.
multi_step_chain = (
    RunnablePassthrough.assign(outline=outline_chain)
    .assign(draft=draft_chain)
    .assign(review=review_chain)
    .assign(final_article=final_chain)
)

with st.sidebar:
    st.header("⚙️ Article settings")
    audience = st.selectbox(
        "Target audience",
        ["Beginners", "College students", "Working professionals", "General audience"]
    )
    sections = st.slider("Outline sections", 3, 8, 5)
    st.info("The app runs four LLM calls in sequence. Each step uses the previous step's output.")

topic = st.text_area(
    "Enter a topic",
    placeholder="Example: How artificial intelligence is changing healthcare",
    height=110
)

if st.button("Build my article", type="primary", use_container_width=True):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        input_data = {
            "topic": topic.strip(),
            "audience": audience,
            "sections": sections,
        }

        try:
            with st.spinner("Running the four-step LLM workflow..."):
                result = multi_step_chain.invoke(input_data)

            st.success("Your multi-step chain completed!")

            tabs = st.tabs(["✨ Final article", "1. Outline", "2. First draft", "3. Editor review", "4. Final output data"])
            with tabs[0]:
                st.markdown(result["final_article"])
                st.download_button(
                    "Download final article",
                    data=result["final_article"],
                    file_name="final_article.md",
                    mime="text/markdown"
                )
            with tabs[1]:
                st.markdown(result["outline"])
            with tabs[2]:
                st.markdown(result["draft"])
            with tabs[3]:
                st.markdown(result["review"])
            with tabs[4]:
                st.json({
                    "topic": result["topic"],
                    "audience": result["audience"],
                    "sections": result["sections"],
                    "completed_steps": ["Outline", "Draft", "Review", "Final article"]
                })

        except Exception as error:
            st.error(f"Something went wrong: {error}")
            st.caption("Check your API key, internet connection, and installed packages.")
