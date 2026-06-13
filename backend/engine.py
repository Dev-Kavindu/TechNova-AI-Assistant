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
# engine.py තියෙන තැන (backend ෆෝල්ඩර් එක)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# ඩොකර් එක ඇතුළෙයි ලෝකල් මැෂින් එකෙයි දෙකේම පාරවල් හරියන්න මේ ලොජික් එක දාමු
# ලෝකල් වින්ඩෝස් වලදී notebooks තියෙන්නේ backend එකෙන් එළියේ (parent ෆෝල්ඩර් එකේ)
PARENT_DIR = os.path.dirname(CURRENT_DIR)
NOTEBOOKS_DIR = os.path.join(PARENT_DIR, "notebooks")

# හැබැයි ඩොකර් එක ඇතුළේදී notebooks ෆෝල්ඩර් එක කෙලින්ම /app එක ඇතුළටම මාුන්ට් කරලා තිබ්බොත්:
if not os.path.exists(NOTEBOOKS_DIR):
    NOTEBOOKS_DIR = os.path.join(CURRENT_DIR, "notebooks")

PERSIST_DIR = os.path.join(NOTEBOOKS_DIR, "my_assignment_vector_db")
COLLECTION_NAME = "vector.db"
KNOWLEDGE_BASE_DIR = os.path.join(NOTEBOOKS_DIR, "knowledge-base")

MODEL = "llama-3.3-70b-versatile"

# Load environment variables from backend/.env file
load_dotenv(dotenv_path=os.path.join(CURRENT_DIR, '.env'), override=True)

# --- Knowledge Base Loading & Chunking ---
folders = glob.glob(os.path.join(KNOWLEDGE_BASE_DIR, "*"))
documents = []

# 🛑 SAFETY CHECK: ෆෝල්ඩර් එකක්වත් නැත්නම් බිල්ඩ් එක ක්‍රෑෂ් නොවී වෝනින් එකක් දෙනවා
if not folders:
    print(f"⚠️ WARNING: Knowledge base directory is empty or not found at: {KNOWLEDGE_BASE_DIR}")

for folder in folders:
    if os.path.isdir(folder):  # ෆයිල්ස් නොවී ෆෝල්ඩර් විතරක් වෙන් කරගන්නවා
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

# 🛑 SAFETY CHECK: ඩොකියුමන්ට්ස් හිස් වුණොත් ChromaDB එකට දීලා ක්‍රෑෂ් කරන්නේ නැතුව 
# ඩමි ඩොකියුමන්ට් එකක් හදලා දෙනවා (Got [] in upsert එරර් එක වඳ වෙන්නම)
if not chunks:
    print("⚠️ WARNING: No markdown documents found! Creating a dummy document to prevent ChromaDB crash.")
    from langchain_core.documents import Document
    chunks = [Document(page_content="Initial knowledge base setup placeholder.", metadata={"category": "general"})]

# --- Embeddings & Vector Store ---
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

if os.path.exists(PERSIST_DIR) and os.listdir(PERSIST_DIR):
    print(f"✅ Loading existing Vector DB from: {PERSIST_DIR}")
    vectore_store = Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embeddings,
        collection_name=COLLECTION_NAME
    )
else:
    print(f"🚀 Creating NEW Vector DB at: {PERSIST_DIR}")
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
_system_prompt = os.getenv("SYSTEM_PROMPT")
if not _system_prompt:
    raise ValueError("SYSTEM_PROMPT environment variable is not set. Check backend/.env file.")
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