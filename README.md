# 🤖 Employee Policy AI: RAG with Gemini + ChromaDB

A beginner-friendly **Retrieval-Augmented Generation (RAG)** app that answers employee questions from a company policy document. It uses **Google Gemini** for embeddings and answers, and **ChromaDB** as a **local vector database**: no cloud vector database, no sign-up, and no extra API key beyond Gemini. Everything runs in a clean **Streamlit** interface.

> 💬 *"How many paid leaves do employees get?"* → the closest policy sections are found in ChromaDB → Gemini answers: *"Employees receive 18 paid leaves per year."*

---

## ✨ Features

- 📄 **Answers from your own document**: uses `employee_policy.txt` as the knowledge base
- 🧠 **Gemini embeddings** with `gemini-embedding-001`
- 💾 **Local, persistent vector database**: ChromaDB saves the data to the `chroma_db/` folder on your machine
- 🔍 **Similarity search**: finds the top 3 most relevant policy sections for each question
- 🛡️ **Strictly grounded answers**: uses only the policy text and replies *"The information is not available in the provided employee policy document."* when the answer isn't there
- 📖 **View retrieved context**: see exactly which policy sections the answer was based on
- 🎨 **Polished Streamlit UI** with a sidebar showing the RAG architecture
- 🧩 **No framework**: plain Python with the Gemini SDK and ChromaDB, great for learning how RAG works

---

## 🏗️ How It Works

### 1️⃣ Ingestion (`ingest.py`, run once)

```
employee_policy.txt ──► Split by paragraph ──► Gemini embeddings ──► Store in ChromaDB
                         (blank lines)                                 (./chroma_db, collection: employee_policy)
```

### 2️⃣ Question Answering (`rag.py`)

```
User question
      │
      ▼
Gemini embedding of the question
      │
      ▼
ChromaDB similarity search ──► Top 3 matching chunks
      │
      ▼
Prompt = policy context + question
      │
      ▼
Gemini LLM ──► Answer + retrieved context shown in the UI
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Python](https://www.python.org/) | Programming language |
| [Google Gen AI SDK](https://pypi.org/project/google-genai/) | Gemini embeddings and answer generation |
| [ChromaDB](https://www.trychroma.com/) | Local, persistent vector database |
| [Streamlit](https://streamlit.io/) | Web interface |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Loads the API key from `.env` |

---

## 📁 Project Structure

```
Rag-VectorDb-App/
├── rag.py                 # Streamlit app: embed question → search ChromaDB → Gemini answer
├── ingest.py              # Splits the policy, creates embeddings, and stores them in ChromaDB
├── employee_policy.txt    # Knowledge base (company leave policy)
├── requirements.txt       # Python dependencies
├── .gitignore             # Keeps .env and chroma_db/ out of Git
├── chroma_db/             # Local vector database (created by ingest.py)
└── .env                   # Your API key (create this yourself, never commit it!)
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/Rag-VectorDb-App.git
cd Rag-VectorDb-App
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

### 5. Ingest the policy into ChromaDB (run once)

```bash
python ingest.py
```

You should see:

```
Total chunks: 7
Processing chunk 1...
...
Processing chunk 7...

✅ Document successfully stored in ChromaDB.
```

This creates a `chroma_db/` folder in the project directory.

### 6. Run the app

```bash
streamlit run rag.py
```

The app opens at **http://localhost:8501**.

---

## 💡 Example Questions

| Question | Expected answer (from the policy) |
|----------|-----------------------------------|
| How many paid leaves do employees get? | 18 paid leaves per year |
| Is a medical certificate required for sick leave? | It may be required for more than 2 consecutive days |
| How early should I apply for planned leave? | At least 5 working days in advance |
| Can I work from home? | Up to 2 days per week, with manager approval |
| How many hours should I work each day? | At least 8 hours |
| What is the dress code? | *Not available in the policy document* |

Click **📖 View Retrieved Context** under an answer to see the policy sections it used.

---

## 📚 Using Your Own Document

1. Replace the text in `employee_policy.txt` with your own content. Separate sections with a **blank line**, because each paragraph becomes one chunk.
2. Run `python ingest.py` again.

> ℹ️ Chunks are saved with fixed IDs (`chunk_0`, `chunk_1`, ...), so re-running ingestion **updates** existing chunks instead of duplicating them. If your new document has **fewer** paragraphs than before, delete the `chroma_db/` folder first so old chunks don't remain.

---

## ⚙️ Configuration

| Setting | Location | Default |
|---------|----------|---------|
| Database folder | `ingest.py`, `rag.py` | `./chroma_db` |
| Collection name | `ingest.py`, `rag.py` | `employee_policy` |
| Embedding model | `ingest.py`, `rag.py` | `gemini-embedding-001` |
| Retrieved chunks (`n_results`) | `rag.py` | `3` |
| LLM model | `rag.py` | `gemini-3.8-flash` |

---

## 🆚 ChromaDB vs. Pinecone

| | ChromaDB (this project) | Pinecone |
|---|---|---|
| **Where data lives** | On your computer (`chroma_db/`) | In the cloud |
| **Account / API key** | Not needed | Required |
| **Setup** | `pip install chromadb` | Create an account and an index |
| **Best for** | Learning, prototypes, local apps | Production and large-scale apps |

---

## 🔮 Ideas for Improvement

- Support PDF and DOCX documents
- Upload documents directly from the Streamlit UI
- Show similarity scores next to the retrieved chunks
- Add chat history for follow-up questions
- Use a smarter text splitter for long documents

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork the repo and open a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If this project helped you understand RAG, give it a star!
