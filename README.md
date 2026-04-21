# ⚖️ LLM-as-Judge Evaluation Framework

This project implements an **LLM-as-Judge system** to evaluate AI-generated answers using structured scoring.

---

## 🚀 Features

* ✅ Evaluate answers using LLM (GPT-based judge)
* ✅ Metrics:

  * Faithfulness
  * Relevancy
  * Precision
* ✅ Parallel evaluation using `asyncio`
* ✅ Store results in SQLite
* ✅ Aggregate scoring

---

## 📂 Project Structure

```
llm-judge-framework/
│── main.py
│── data.json
│── requirements.txt
│── README.md
```

---

## ⚙️ Setup

### 1. Clone Repo

```
git clone https://github.com/summykumari567/llm-judge-framework.git
cd llm-judge-framework
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Add API Key

Edit in `main.py`:

```
client = AsyncOpenAI(api_key="YOUR_API_KEY")
```

---

## ▶️ Run

```
python main.py
```

---

## 📊 Output

* Stores evaluation results in `results.db`
* Prints aggregate scores:

```
Faithfulness: 0.85
Relevancy:   0.90
Precision:   0.80
```

---

## 🧠 How It Works

1. Input dataset (question, context, answer)
2. LLM evaluates each answer
3. Returns structured JSON scores
4. Store results in SQLite
5. Compute aggregate metrics

---

## 🔥 Real Use Cases

* Evaluate RAG systems
* Benchmark LLM responses
* QA system validation
* AI product testing

---

## 📦 Requirements

```
openai
```

---

## 👩‍💻 Author

**Summy Kumari**
GitHub: https://github.com/summykumari567

---

## ⭐ Support

If you found this useful, give it a ⭐ on GitHub!
