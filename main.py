import asyncio
import sqlite3
import json
from openai import AsyncOpenAI

# -----------------------------
# 1. OpenAI Client
# -----------------------------
client = AsyncOpenAI(api_key="YOUR_API_KEY")

# -----------------------------
# 2. Judge Prompt
# -----------------------------
JUDGE_PROMPT = """
Rate the answer on these dimensions (0.0–1.0):
1. faithfulness: Is the answer grounded in the context?
2. relevancy: Does the answer address the question?
3. precision: Is the context relevant to the question?

Return JSON:
{"faithfulness": float, "relevancy": float, "precision": float}
"""

# -----------------------------
# 3. SQLite Setup
# -----------------------------
conn = sqlite3.connect("results.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS evaluations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    answer TEXT,
    faithfulness REAL,
    relevancy REAL,
    precision REAL
)
""")
conn.commit()

# -----------------------------
# 4. Judge Function
# -----------------------------
async def judge_single(question, context, answer):
    response = await client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": JUDGE_PROMPT},
            {"role": "user", "content": f"Q: {question}\nContext: {context}\nAnswer: {answer}"}
        ],
        response_format={"type": "json_object"}
    )

    return json.loads(response.choices[0].message.content)

# -----------------------------
# 5. Evaluate Dataset (Parallel)
# -----------------------------
async def evaluate_all(data):
    tasks = [
        judge_single(item["question"], item["context"], item["answer"])
        for item in data
    ]

    results = await asyncio.gather(*tasks)

    # Save to DB
    for item, score in zip(data, results):
        cur.execute(
            "INSERT INTO evaluations (question, answer, faithfulness, relevancy, precision) VALUES (?, ?, ?, ?, ?)",
            (
                item["question"],
                item["answer"],
                score["faithfulness"],
                score["relevancy"],
                score["precision"]
            )
        )

    conn.commit()
    return results

# -----------------------------
# 6. Aggregate Scores
# -----------------------------
def aggregate_scores():
    cur.execute("""
    SELECT 
        AVG(faithfulness),
        AVG(relevancy),
        AVG(precision)
    FROM evaluations
    """)

    avg = cur.fetchone()

    print("\n📊 Aggregate Scores:")
    print(f"Faithfulness: {avg[0]:.2f}")
    print(f"Relevancy:   {avg[1]:.2f}")
    print(f"Precision:   {avg[2]:.2f}")

# -----------------------------
# 7. Run
# -----------------------------
if __name__ == "__main__":
    with open("data.json") as f:
        data = json.load(f)

    asyncio.run(evaluate_all(data))
    aggregate_scores()