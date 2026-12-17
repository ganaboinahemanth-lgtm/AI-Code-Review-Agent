
import os
import streamlit as st
from groq import Groq
from hindsight_client import Hindsight
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Code Review Agent",
    page_icon="🤖",
    layout="wide"
)

BANK_ID = "code-review-agent"

@st.cache_resource
def get_groq():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))

@st.cache_resource
def get_hindsight():
    return Hindsight(
        base_url=os.getenv("HINDSIGHT_BASE_URL"),
        api_key=os.getenv("HINDSIGHT_API_KEY")
    )

st.title("🤖 AI Code Review Agent")
st.caption("An intelligent coding assistant that reviews code, learns your preferences, and improves with every interaction.")

try:
    groq = get_groq()
    hindsight = get_hindsight()
except Exception as e:
    st.error(f"Connection error: {e}")
    st.stop()

st.divider()

with st.sidebar:
    st.header("🧠 Agent Memory")
    st.write("Your agent learns from every saved feedback.")
    st.info("Hindsight memory is enabled.")
    st.write("**Memory Bank:**")
    st.code(BANK_ID)
    st.divider()
    st.caption("Powered by Groq + Hindsight")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("💻 Submit Your Code")
    language = st.selectbox(
        "Programming Language",
        ["Python", "JavaScript"]
    )

    code = st.text_area(
        "Paste your code here",
        height=350,
        placeholder="Write or paste your code..."
    )

    review_button = st.button(
        "🔍 Review Code",
        type="primary",
        use_container_width=True
    )

with col2:
    st.subheader("📋 Code Review Results")

    if review_button:
        if not code.strip():
            st.warning("Please enter some code first.")
        else:
            with st.spinner("Recalling memories and reviewing your code..."):
                try:
                    memories = hindsight.recall(
                        bank_id=BANK_ID,
                        query=f"Coding preferences, common mistakes and previous feedback relevant to {language} code review."
                    )

                    memory_text = "\n".join(
                        [item.text for item in memories.results]
                    ) if memories.results else "No previous memories found."

                    response = groq.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "system",
                                "content": f"""
You are an expert beginner-friendly code review assistant.
Review {language} code.
Explain bugs, why they matter, and how to fix them.
Give corrected code and a small test example.
Use past developer preferences when relevant.

Past memories:
{memory_text}
"""
                            },
                            {
                                "role": "user",
                                "content": code
                            }
                        ],
                        temperature=0.2
                    )

                    st.session_state.review = response.choices[0].message.content
                    st.session_state.memories = memory_text
                    st.session_state.review_code = code
                    st.session_state.language = language

                except Exception as e:
                    st.error(f"Review failed: {e}")

    if "review" in st.session_state:
        st.markdown(st.session_state.review)

        with st.expander("🧠 Memories used for this review"):
            st.write(st.session_state.memories)

st.divider()

st.subheader("📝 Teach Your Agent")
st.write("Your feedback helps the agent improve future code reviews.")

if "review" in st.session_state:
    feedback_choice = st.radio(
        "What do you think about the suggestions?",
        ["Accepted", "Partially accepted", "Rejected"],
        horizontal=True
    )

    feedback = st.text_area(
        "What should the agent remember for future reviews?",
        placeholder="Example: Always explain errors simply and provide test examples."
    )

   
if st.button("💾 Save Feedback to Hindsight"):
    if not feedback.strip():
        st.warning("Please enter feedback before saving.")
    else:
        try:
            hindsight.retain(
                bank_id=BANK_ID,
                content=(
                    f"For {st.session_state.language} code reviews, "
                    f"the developer {feedback_choice.lower()} the suggestions. "
                    f"Feedback: {feedback}"
                ),
                context="Code review feedback"
            )
            st.success("Feedback saved! Your agent can use this memory in future code reviews.")
        except Exception as e:
            st.error(f"Could not save feedback: {e}")
else:
    st.info("Submit code for review first, then teach your agent using feedback.")


st.divider()
st.caption("AI Code Review Agent | Built with Groq, Hindsight and Streamlit")
