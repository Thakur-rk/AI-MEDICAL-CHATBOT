import streamlit as st

st.set_page_config(
    page_title="MedAssist AI",
    page_icon="🩺",
    layout="wide"
)

# ---------- Custom Design ----------

st.markdown("""
<style>
    .stApp {
        background-color: #f4f8f7;
        color: #172b2a;
    }

    [data-testid="stSidebar"] {
        background-color: #e7f2ef;
    }

    .main .block-container {
        max-width: 1050px;
        padding-top: 2rem;
    }

    .hero {
        text-align: center;
        padding: 25px;
        background: #ffffff;
        border: 1px solid #dce8e5;
        border-radius: 16px;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: #087f72;
        font-size: 38px;
    }

    .hero p {
        color: #637773;
        font-size: 16px;
    }

    .stButton > button {
        width: 100%;
        border: 1px solid #c9ded8;
        border-radius: 10px;
        background-color: white;
        color: #164c43;
        min-height: 55px;
    }

    .stButton > button:hover {
        background-color: #d9f3eb;
        border-color: #087f72;
        color: #087f72;
    }

    [data-testid="stChatMessage"] {
        background-color: white;
        border: 1px solid #e1eae7;
        border-radius: 12px;
        padding: 12px;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Session State ----------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "category" not in st.session_state:
    st.session_state.category = "General"


def clear_chat():
    st.session_state.messages = []


# ---------- Sidebar ----------

with st.sidebar:

    st.title("🩺 MedAssist AI")

    st.caption("AI Medical Knowledge Assistant")

    st.button(
        "➕ New Conversation",
        on_click=clear_chat,
        use_container_width=True
    )

    st.divider()

    st.subheader("Explore Topics")

    st.session_state.category = st.radio(
        "Medical categories",
        [
            "General",
            "Symptoms",
            "Medical Conditions",
            "Medicines",
            "Wellness"
        ],
        index=[
            "General",
            "Symptoms",
            "Medical Conditions",
            "Medicines",
            "Wellness"
        ].index(st.session_state.category)
    )

    st.divider()

    st.subheader("Conversation")

    st.metric(
        "Questions asked",
        sum(
            m["role"] == "user"
            for m in st.session_state.messages
        )
    )

    history = "\n\n".join(
        f"{m['role'].upper()}: {m['content']}"
        for m in st.session_state.messages
    )

    st.download_button(
        "📥 Download Chat",
        data=history,
        file_name="medical_chat.txt",
        mime="text/plain",
        disabled=not bool(history),
        use_container_width=True
    )

    st.button(
        "🗑️ Clear Chat",
        on_click=clear_chat,
        use_container_width=True
    )

    st.divider()

    st.caption("Powered by RAG and AI")


# ---------- Header ----------

st.markdown("""
<div class="hero">
    <h1>🩺 MedAssist AI</h1>
    <p>Your intelligent medical knowledge assistant</p>
</div>
""", unsafe_allow_html=True)

st.warning(
    "For educational purposes only. "
    "Not a substitute for professional medical advice."
)

# ---------- Suggested Questions ----------

suggestions = {
    "General": [
        "What is diabetes?",
        "What causes high blood pressure?",
        "What is the immune system?",
        "What is a complete blood count?"
    ],
    "Symptoms": [
        "What are common causes of headaches?",
        "What is a fever?",
        "What are common symptoms of dehydration?",
        "What can cause fatigue?"
    ],
    "Medical Conditions": [
        "What is asthma?",
        "What is anemia?",
        "What is hypertension?",
        "What is arthritis?"
    ],
    "Medicines": [
        "What are antibiotics?",
        "What is antibiotic resistance?",
        "What are antihistamines?",
        "What are vaccines?"
    ],
    "Wellness": [
        "Why is sleep important?",
        "What is a balanced diet?",
        "Why is physical activity important?",
        "What is preventive healthcare?"
    ]
}

selected_question = None

if not st.session_state.messages:

    st.subheader("👋 How can I help you today?")

    st.write(
        "Choose a topic or ask your own medical question."
    )

    st.markdown("#### Suggested questions")

    questions = suggestions[st.session_state.category]

    col1, col2 = st.columns(2)

    for i, question in enumerate(questions):

        column = col1 if i % 2 == 0 else col2

        with column:
            if st.button(
                question,
                key=f"suggestion_{i}",
                use_container_width=True
            ):
                selected_question = question


# ---------- Display Previous Messages ----------

def display_sources(sources):

    if not sources:
        return

    if isinstance(sources, (str, dict)):
        sources = [sources]

    with st.expander("📚 Retrieved Sources"):
        for source in sources:
            st.write(source)


for message in st.session_state.messages:

    avatar = "👤" if message["role"] == "user" else "🩺"

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):

        st.markdown(message["content"])

        display_sources(message.get("sources"))


# ---------- Chat Input ----------

typed_question = st.chat_input(
    "Ask your medical question here..."
)

question = typed_question or selected_question


# ---------- Generate Response ----------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user", avatar="👤"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="🩺"):

        try:

            with st.spinner("Searching medical knowledge..."):

                from rag_chatbot import rag_response

            answer, sources = rag_response(
    question,
    st.session_state.messages[:-1]
)

            st.markdown(answer)

            display_sources(sources)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })

            st.rerun()

        except Exception as e:

            print(f"Chatbot error: {e}")

            st.error(
                "Unable to generate a response. "
                "Please check the terminal and try again."
            )