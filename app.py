import streamlit as st
from groq import Groq
import os
from PyPDF2 import PdfReader

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="LearnMate",
    page_icon="📘",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
body {
    background-color: #f4f6fb;
}
h1 {
    color: #1f2937;
    font-size: 42px;
    font-weight: 700;
    text-align: center;
    margin-bottom: 10px;
}
.card {
    background-color: white;
    padding: 25px;
    border-radius: 16px;
    box-shadow: 0px 6px 15px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}
.stButton>button {
    background-color: #4F46E5;
    color: white;
    font-weight: 600;
    border-radius: 8px;
    padding: 0.5rem 1rem;
    border: none;
}
.stButton>button:hover {
    background-color: #6366F1;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- GROQ CLIENT ----------------
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ---------------- HELPER FUNCTIONS ----------------
def groq_response(prompt, max_tokens=500):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a helpful AI tutor."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4,
        max_tokens=max_tokens
    )
    return response.choices[0].message.content

def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text

# ---------------- TITLE ----------------
st.markdown("<h1>📘 LearnMate</h1>", unsafe_allow_html=True)
st.caption("Your AI-powered learning companion: Explain • Summarize • Quiz • Flashcards")

# ---------------- TABS ----------------
tab1, tab2, tab3, tab4 = st.tabs(
    ["🧠 Explain", "📝 Summarize Notes", "❓ Quiz", "📚 Flashcards"]
)

# =================================================
# 🧠 EXPLAIN TAB
# =================================================
with tab1:
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🧠 Explain a Topic Simply")
        topic = st.text_area(
            "Enter your topic",
            height=150,
            placeholder="Example: Explain supervised machine learning"
        )
        if st.button("✨ Explain Topic"):
            if topic.strip() == "":
                st.warning("Please enter a topic")
            else:
                with st.spinner("Explaining... 🤖"):
                    prompt = f"Explain the topic in simple terms with examples:\n{topic}"
                    result = groq_response(prompt)
                    st.success("Done!")
                    st.write(result)
        st.markdown('</div>', unsafe_allow_html=True)

# =================================================
# 📝 SUMMARY TAB
# =================================================
with tab2:
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📝 Summarize Notes (Drag & Drop PDF/TXT)")
        uploaded_file = st.file_uploader(
            "Upload your PDF or TXT file here",
            type=["pdf", "txt"]
        )

        if uploaded_file:
            with st.spinner("Reading file... 📄"):
                if uploaded_file.type == "application/pdf":
                    text = read_pdf(uploaded_file)
                else:
                    text = uploaded_file.read().decode("utf-8")

            if st.button("✨ Generate Summary"):
                with st.spinner("Summarizing... 🤖"):
                    prompt = f"Summarize the following notes clearly:\n{text}"
                    summary = groq_response(prompt, max_tokens=400)
                    st.success("Summary Ready!")
                    st.write(summary)
        st.markdown('</div>', unsafe_allow_html=True)

# =================================================
# ❓ QUIZ TAB
# =================================================
with tab3:
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("❓ Generate Quiz Questions")
        quiz_topic = st.text_area(
            "Enter topic for quiz",
            height=130,
            placeholder="Example: Python basics"
        )
        if st.button("✨ Generate Quiz"):
            if quiz_topic.strip() == "":
                st.warning("Please enter a topic")
            else:
                with st.spinner("Creating quiz... 🤖"):
                    prompt = (
                        "Generate 5 multiple choice questions with answers "
                        f"from the following topic:\n{quiz_topic}"
                    )
                    quiz = groq_response(prompt)
                    st.success("Quiz Generated!")
                    st.write(quiz)
        st.markdown('</div>', unsafe_allow_html=True)

# =================================================
# 📚 FLASHCARDS TAB
# =================================================
with tab4:
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📚 Create Flashcards")
        flash_topic = st.text_area(
            "Enter topic for flashcards",
            height=130,
            placeholder="Example: Operating System concepts"
        )
        if st.button("✨ Generate Flashcards"):
            if flash_topic.strip() == "":
                st.warning("Please enter a topic")
            else:
                with st.spinner("Creating flashcards... 🤖"):
                    prompt = (
                        "Create flashcards in Question and Answer format "
                        f"from the following topic:\n{flash_topic}"
                    )
                    flashcards = groq_response(prompt)
                    st.success("Flashcards Ready!")
                    st.write(flashcards)
        st.markdown('</div>', unsafe_allow_html=True)