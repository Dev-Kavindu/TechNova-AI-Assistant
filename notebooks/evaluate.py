import json
import time
import os

# Import functions from your rag_pipeline.py
try:
    from rag_pipeline import answer_question, retrieve_documents
except ImportError:
    print("❌ ERROR: 'rag_pipeline.py' not found!")
    print("Please ensure 'rag_pipeline.py' is in the same directory before running 'evaluate.py'.")
    exit(1)

# --- Path Setup ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVAL_PATH = os.path.join(BASE_DIR, "evaluation", "questions.json")

if not os.path.exists(EVAL_PATH):
    EVAL_PATH = os.path.join(BASE_DIR, "notebooks", "evaluation", "questions.json")
if not os.path.exists(EVAL_PATH):
    EVAL_PATH = "questions.json"

if not os.path.exists(EVAL_PATH):
    print(f"❌ ERROR: 'questions.json' could not be found! (Checked path: {EVAL_PATH})")
    exit(1)

# Load the evaluation questions
with open(EVAL_PATH, "r", encoding="utf-8") as f:
    eval_data = json.load(f)

questions = eval_data["questions"]
total_questions = len(questions)

passed_count = 0
total_retrieval_precision_hits = 0
evaluation_results = []

print(f"🚀 Starting TechNova RAG System Evaluation for {total_questions} questions...\n")

# Loop through each question sequentially
for item in questions:
    q_id = item["id"]
    category = item["category"]
    question = item["question"]
    must_mention = item["must_mention"]
    expected_sources = item.get("expected_sources", [])
    
    print(f"Testing {q_id} [{category}]...")
    
    try:
        # 1. Retrieve documents from Vector DB
        retrieved_chunks = retrieve_documents(query=question, category=category)
        
        retrieved_sources = []
        for doc in retrieved_chunks:
            src = doc.metadata.get("source", "")
            if src:
                # ෆයිල් නම විතරක් පිරිසිදුව වෙන් කරලා ගන්නවා (e.g., "nova_phone_x1.md")
                clean_src = os.path.basename(src)
                if clean_src not in retrieved_sources:
                    retrieved_sources.append(clean_src)

        # 2. Get the model's final response
        answer = answer_question(question=question, history=[], category=category)
        
        # 3. Evaluation Logic for Accuracy
        missing_words = [word for word in must_mention if word.lower() not in answer.lower()]
        is_pass = len(missing_words) == 0
        
        if is_pass:
            passed_count += 1
            
        # 4. Corrected Retrieval Precision Calculation (THE FIX)
        has_source_hit = False
        if expected_sources:
            for exp_src in expected_sources:
                # expected source එකේ ෆයිල් නම විතරක් අරන් බලනවා
                clean_exp = os.path.basename(exp_src)
                if any(clean_exp in ret_src for ret_src in retrieved_sources):
                    has_source_hit = True
                    break
            if has_source_hit:
                total_retrieval_precision_hits += 1
        else:
            # Out of scope queries වලට expected_sources හිස් නම් එක hit එකක් විදියට ගන්නවා
            has_source_hit = True
            total_retrieval_precision_hits += 1

        # Append per-question breakdown
        evaluation_results.append({
            "id": q_id,
            "question": question,
            "predicted_answer": answer,
            "retrieved_sources": retrieved_sources,
            "passed": is_pass,
            "missing_words": missing_words,
            "score": 1.0 if is_pass else 0.0
        })
        
    except Exception as e:
        print(f"❌ Error evaluating {q_id}: {str(e)}")
        evaluation_results.append({
            "id": q_id,
            "question": question,
            "predicted_answer": f"Error invoking LLM pipeline: {str(e)}",
            "retrieved_sources": [],
            "passed": False,
            "missing_words": must_mention,
            "score": 0.0
        })
        
    # Cool-down delay to respect Groq API rate limits
    time.sleep(2)

# Calculate Overall Metrics
answer_score_avg = passed_count / total_questions
retrieval_precision = total_retrieval_precision_hits / total_questions

# Verify if q16 (out-of-scope query) was correctly handled/refused
refused_correctly = False
for res in evaluation_results:
    if res["id"] == "q16" and res["passed"]:
        refused_correctly = True

print("\n" + "="*50)
print(f"🏆 FINAL EVALUATION METRICS SUMMARY")
print(f"   - Total Questions: {total_questions}")
print(f"   - Answer Score Average (Accuracy): {answer_score_avg * 100:.2f}%")
print(f"   - Retrieval Precision: {retrieval_precision * 100:.2f}%")
print(f"   - Out-of-scope Refused Correctly: {refused_correctly}")
print("="*50)

# Format the output into the project's exact required JSON layout
final_json_output = {
    "summary": {
        "total_questions": total_questions,
        "retrieval_precision": retrieval_precision,
        "answer_score_avg": answer_score_avg,
        "refused_correctly": refused_correctly
    },
    "per_question": evaluation_results
}

# Save results into eval_results.json
with open(os.path.join(BASE_DIR, "eval_results.json"), "w", encoding="utf-8") as f:
    json.dump(final_json_output, f, indent=4)
    
print("\n✅ Evaluation complete! 'eval_results.json' successfully generated.")