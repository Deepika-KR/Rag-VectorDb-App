import os
import chromadb
import streamlit as st

from dotenv import load_dotenv
from google import genai


# --------------------------------------------------
# 1. Streamlit configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Employee Policy AI",
    page_icon="🤖",
    layout="centered"
)


# --------------------------------------------------
# 2. Custom UI styling
# --------------------------------------------------

st.markdown("""
<style>

.main-title {
    font-size: 36px;
    font-weight: bold;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 30px;
}

.answer-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #f5f7fa;
    border: 1px solid #ddd;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. Load environment variables
# --------------------------------------------------

load_dotenv()


# --------------------------------------------------
# 4. Get Gemini API key
# --------------------------------------------------

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:

    st.error(
        "GEMINI_API_KEY is missing. "
        "Please add it to your .env file."
    )

    st.stop()


# --------------------------------------------------
# 5. Create Gemini client
# --------------------------------------------------

client = genai.Client(
    api_key=api_key
)


# --------------------------------------------------
# 6. Create ChromaDB client
# --------------------------------------------------

chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)


# --------------------------------------------------
# 7. Load collection
# --------------------------------------------------

collection = chroma_client.get_or_create_collection(
    name="employee_policy"
)


# --------------------------------------------------
# 8. UI Header
# --------------------------------------------------

st.markdown(
    '<div class="main-title">'
    '🤖 Employee Policy AI'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'RAG + Google Gemini + ChromaDB'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# 9. Sidebar
# --------------------------------------------------

with st.sidebar:

    st.header("📚 RAG Architecture")

    st.write("🔹 Document")
    st.write("🔹 Chunking")
    st.write("🔹 Gemini Embeddings")
    st.write("🔹 ChromaDB")
    st.write("🔹 Similarity Search")
    st.write("🔹 Gemini LLM")

    st.divider()

    st.info(
        "Ask questions related to the "
        "employee policy document."
    )


# --------------------------------------------------
# 10. User question
# --------------------------------------------------

question = st.text_input(
    "💬 Ask a question",
    placeholder="Example: How many paid leaves do employees get?"
)


# --------------------------------------------------
# 11. Ask AI
# --------------------------------------------------

if st.button(
    "🔍 Ask AI",
    use_container_width=True
):

    if not question.strip():

        st.warning(
            "Please enter a question."
        )

        st.stop()


    # --------------------------------------------------
    # 12. Create embedding for question
    # --------------------------------------------------

    with st.spinner(
        "🔎 Searching the policy..."
    ):

        question_response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=question
        )

        question_embedding = (
            question_response.embeddings[0].values
        )


    # --------------------------------------------------
    # 13. Search ChromaDB
    # --------------------------------------------------

    with st.spinner(
        "📚 Retrieving relevant information..."
    ):

        results = collection.query(
            query_embeddings=[question_embedding],
            n_results=3
        )


    # --------------------------------------------------
    # 14. Get retrieved documents
    # --------------------------------------------------

    retrieved_chunks = results["documents"][0]


    # --------------------------------------------------
    # 15. Create context
    # --------------------------------------------------

    context = "\n\n".join(
        retrieved_chunks
    )


    # --------------------------------------------------
    # 16. Create RAG prompt
    # --------------------------------------------------

    prompt = f"""
You are an employee policy assistant.

Answer the question using ONLY the
information provided in the context.

Do not use outside knowledge.

If the answer is not available in the context,
say exactly:

"The information is not available in the
provided employee policy document."

Context:
{context}

Question:
{question}

Answer:
"""


    # --------------------------------------------------
    # 17. Generate answer
    # --------------------------------------------------

    with st.spinner(
        "🤖 Generating answer..."
    ):

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )


    # --------------------------------------------------
    # 18. Display answer
    # --------------------------------------------------

    st.markdown(
        "### 🤖 AI Answer"
    )

    st.markdown(
        f"""
        <div class="answer-box">
        {response.text}
        </div>
        """,
        unsafe_allow_html=True
    )


    # --------------------------------------------------
    # 19. Show retrieved chunks
    # --------------------------------------------------

    with st.expander(
        "📖 View Retrieved Context"
    ):

        for index, chunk in enumerate(
            retrieved_chunks
        ):

            st.markdown(
                f"**Chunk {index + 1}**"
            )

            st.write(chunk)

            st.divider()