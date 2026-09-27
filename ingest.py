import os
import chromadb

from dotenv import load_dotenv
from google import genai


# --------------------------------------------------
# 1. Load environment variables
# --------------------------------------------------

load_dotenv()


# --------------------------------------------------
# 2. Get Gemini API key
# --------------------------------------------------

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is missing in .env file"
    )


# --------------------------------------------------
# 3. Create Google GenAI client
# --------------------------------------------------

client = genai.Client(
    api_key=api_key
)


# --------------------------------------------------
# 4. Create persistent ChromaDB client
# --------------------------------------------------

chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)


# --------------------------------------------------
# 5. Create/Get collection
# --------------------------------------------------

collection = chroma_client.get_or_create_collection(
    name="employee_policy"
)


# --------------------------------------------------
# 6. Read employee policy document
# --------------------------------------------------

with open(
    "employee_policy.txt",
    "r",
    encoding="utf-8"
) as file:

    document = file.read()


# --------------------------------------------------
# 7. Split document into chunks
# --------------------------------------------------

chunks = [
    chunk.strip()
    for chunk in document.split("\n\n")
    if chunk.strip()
]


print(f"Total chunks: {len(chunks)}")


# --------------------------------------------------
# 8. Create embeddings and store in ChromaDB
# --------------------------------------------------

for index, chunk in enumerate(chunks):

    print(f"Processing chunk {index + 1}...")

    # Create embedding
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=chunk
    )

    embedding = response.embeddings[0].values

    # Store in ChromaDB
    collection.upsert(
        ids=[f"chunk_{index}"],
        documents=[chunk],
        embeddings=[embedding]
    )


print("\n✅ Document successfully stored in ChromaDB.")