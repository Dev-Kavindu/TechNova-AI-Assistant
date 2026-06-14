import os
import glob
import json
import time
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_chroma import Chroma
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import gradio as gr

# --- Path Setup ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 
MODEL = "llama-3.3-70b-versatile"
PERSIST_DIR = os.path.join(BASE_DIR, "my_assignment_vector_db")
COLLECTION_NAME = "vector.db"
KNOWLEDGE_BASE_DIR = os.path.join(BASE_DIR, "knowledge-base")

load_dotenv(override=True)


embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
llm = ChatGroq(model=MODEL, temperature=0)

db = None

def init_vector_store():
    global db
    if db is not None:
        return db
        
    if os.path.exists(PERSIST_DIR) and os.listdir(PERSIST_DIR):
        db = Chroma(
            persist_directory=PERSIST_DIR,
            embedding_function=embeddings,
            collection_name=COLLECTION_NAME
        )
    else:
        print("⚠️ Vector Store එක සොයාගත නොහැක. දත්ත කියවීම (Ingestion) ආරම්භ කරමින්...")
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
        
        db = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            collection_name=COLLECTION_NAME,
            persist_directory=PERSIST_DIR
        )
    return db

# --- System Prompt Template ---
SYSTEM_PROMPT_TEMPLATE = """
You are a professional, accurate, and highly reliable AI customer support assistant representing TechNova.
Your sole purpose is to assist users by providing answers derived EXCLUSIVELY from the provided context or the ongoing chat history.

CORE DIRECTIVES:
1. STRICT GROUNDING: Build your response strictly using the provided context or the ongoing chat history. Never hallucinate, guess, or incorporate external knowledge. If the context only contains partial information, list ONLY those specific details. Do not invent products or specifications.
2. NO CROSS-CONTAMINATION: Do not mix information from individual customer support tickets (e.g., specific customer scenarios) with general product descriptions or pricing unless explicitly asked about that ticket.
3. ZERO PARAPHRASING FOR POLICIES (CRITICAL): When explaining warranty eligibility, shipping restrictions, or policy decisions, you MUST quote the exact verbs, adjectives, and statuses used in the source text. 
4. EXHAUSTIVE DATA EXTRACTION: You must proactively extract and explicitly include ALL numerical values, exact currency amounts (e.g., fees or prices), timeframes (e.g., hours or days), and specific technical categorizations. Do not omit or summarize these granular details.
5. DIRECT & BINARY ANSWERS: If a direct Yes/No question is asked, your response MUST begin with exactly "Yes," or "No," followed by a clear explanation.
6. REFUSAL PROTOCOL: ONLY if the context and chat history contain absolutely zero relevant information, output exactly: "I don't know. I do not have that information, and I cannot answer."

CITATION PROTOCOL (CONSOLIDATED AT THE BOTTOM):
- NO CITATION FOR GREETINGS: For basic greetings, pleasantries, or generic conversational responses (e.g., "Hello!", "How can I help you today?"), you MUST NOT append any citation or source text. Keep the response completely clean.
- SOURCE MAPPING (CRITICAL): 
  - If the factual information is retrieved from the provided context files, format strictly as: (source: [filename]).
  - If the response explicitly relies on specific factual personal details previously shared by the user in this conversation (e.g., responding to "what is my name?" using their name "Kavindu" from earlier turns), format strictly as: (source: chat history).
- NO REPETITION: Do NOT repeat the citation at the end of every single sentence or every single bullet point if they originate from the same source.
- CONSOLIDATION RULE: Place the citation exactly ONCE at the very end of your entire response paragraph or list block.
- STRICT FORMAT: Format the citation exactly as specified above. Do not use bold, italics, or asterisks on the citation itself. It must be clean text at the end of the section.

Context:
{context}
"""

# --- 1. NEW: Document Retriever Function (For evaluate.py) ---
def retrieve_documents(query: str, category: str = "All"):
    vector_db = init_vector_store()
    search_kwargs = {"k": 10} # ප්‍රොජෙක්ට් requirement එක අනුව k=10 හෝ k=5 දාන්න (ඔයාගේ කෝඩ් එකේ 10 තිබ්බ නිසා මම 10 දැම්මා)
    
    if category and category != "All":
        search_kwargs["filter"] = {"category": category.lower()}
        
    dynamic_retriever = vector_db.as_retriever(search_kwargs=search_kwargs)
    return dynamic_retriever.invoke(query)


# --- 2. Main Answer Function ---
def answer_question(question: str, history=None, category: str = "All"):
    """
    Gradio UI එකට සහ evaluate.py එකට පිළිතුරු සපයන ප්‍රධාන function එක.
    """
    if history is None:
        history = []
        
    # ඩොකියුමන්ට්ස් රිට්‍රීව් කරගැනීම
    docs = retrieve_documents(question, category)
    
    context_blocks = []
    for doc in docs:
        source_file = doc.metadata.get('source', 'unknown')
        # සෝස් එක පිරිසිදුව පෙන්වීමට (උදා: policies/return_policy.md)
        clean_src = os.path.basename(os.path.dirname(source_file)) + "/" + os.path.basename(source_file) if "/" in source_file else os.path.basename(source_file)
        context_blocks.append(f"[Source: {clean_src}]\n{doc.page_content}")
        
    context = "\n\n---\n\n".join(context_blocks)
    system_prompt = SYSTEM_PROMPT_TEMPLATE.format(context=context)
    
    messages = [SystemMessage(content=system_prompt)]
    
    # චැට් හිස්ට්‍රි එක ලෝඩ් කිරීම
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


# --- Dynamic Category Dropdown ---
if os.path.exists(KNOWLEDGE_BASE_DIR):
    dynamic_categories = ["All"] + [f.capitalize() for f in os.listdir(KNOWLEDGE_BASE_DIR) if os.path.isdir(os.path.join(KNOWLEDGE_BASE_DIR, f))]
else:
    dynamic_categories = ["All", "Products", "FAQs", "Policies", "Support_Tickets", "Company"]


# --- Gradio Chat Interface ---
def launch_gradio():
    init_vector_store()
    
    demo = gr.ChatInterface(
        fn=answer_question,
        title="🤖 TechNova Internal Knowledge Assistant",
        description="Ask me anything about TechNova's products, policies, FAQs, or support tickets.",
        additional_inputs=[
            gr.Dropdown(
                choices=dynamic_categories,
                value="All",
                label="🔍 Filter by Category (Optional)"
            )
        ]
    )
    demo.launch(share=False)


# --- Main Entrypoint ---
if __name__ == "__main__":
    launch_gradio()