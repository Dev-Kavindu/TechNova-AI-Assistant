import os
import glob
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_chroma import Chroma
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# --- Path Setup ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL = "llama-3.3-70b-versatile"
NOTEBOOKS_DIR = os.path.join(BASE_DIR, "notebooks")
PERSIST_DIR = os.path.join(NOTEBOOKS_DIR, "my_assignment_vector_db")
COLLECTION_NAME = "vector.db"
KNOWLEDGE_BASE_DIR = os.path.join(NOTEBOOKS_DIR, "knowledge-base")

# Load environment variables from backend/.env file
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'), override=True)

# --- Knowledge Base Loading & Chunking ---
folders = glob.glob(os.path.join(KNOWLEDGE_BASE_DIR, "*"))
documents = []
for folder in folders:
    category = os.path.basename(folder).lower()
    loader = DirectoryLoader(
        folder,
        glob="**/*.md",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"}
    )
    folder_docs = loader.load()
    for doc in folder_docs:
        doc.metadata["category"] = category
        documents.append(doc)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150,
)
chunks = text_splitter.split_documents(documents)

# --- Embeddings & Vector Store ---
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
if os.path.exists(PERSIST_DIR) and os.listdir(PERSIST_DIR):
    vectore_store = Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embeddings,
        collection_name=COLLECTION_NAME
    )
else:
    vectore_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=PERSIST_DIR
    )
db = vectore_store

# --- Retriever & LLM ---
retriever = db.as_retriever(search_kwargs={"k": 10})
llm = ChatGroq(model=MODEL, temperature=0)

# --- System Prompt Template ---
# Load from environment variable and unescape newlines
_system_prompt = os.getenv("SYSTEM_PROMPT")
if not _system_prompt:
    raise ValueError("SYSTEM_PROMPT environment variable is not set. Check backend/.env file.")
# Unescape literal \n to actual newlines
SYSTEM_PROMPT_TEMPLATE = _system_prompt.replace('\\n', '\n')

def answer_question(question: str, category: str = "All", history=None):
    search_kwargs = {"k": 10}
    if category and category != "All":
        search_kwargs["filter"] = {"category": category.lower()}
    dynamic_retriever = db.as_retriever(search_kwargs=search_kwargs)
    docs = dynamic_retriever.invoke(question)
    context_blocks = []
    for doc in docs:
        source_file = doc.metadata.get('source', 'unknown')
        context_blocks.append(f"[Source: {source_file}]\n{doc.page_content}")
    context = "\n\n---\n\n".join(context_blocks)
    system_prompt = SYSTEM_PROMPT_TEMPLATE.format(context=context)
    messages = [SystemMessage(content=system_prompt)]
    if history:
        for message in history:
            if isinstance(message, dict):
                role = message.get("role")
                content = message.get("content")
                if role == "user":
                    messages.append(HumanMessage(content=content))
                elif role == "assistant":
                    messages.append(AIMessage(content=content))
            else:
                user_msg, ai_msg = message[0], message[1]
                messages.append(HumanMessage(content=user_msg))
                messages.append(AIMessage(content=ai_msg))
    messages.append(HumanMessage(content=question))
    try:
        response = llm.invoke(messages)
        return response.content
    except Exception as e:
        return f"Error invoking LLM: {str(e)}"
