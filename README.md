# 🤖 AI-Powered Customer Support Agent

An intelligent **Multi-Agent Customer Support System** built using **LangGraph**, **LangChain**, **ChromaDB**, **HuggingFace Embeddings**, and **Streamlit**.

The application automatically analyzes customer support tickets, routes them to specialized AI agents, retrieves relevant knowledge using **Retrieval-Augmented Generation (RAG)**, and generates accurate, context-aware responses. It also incorporates a **Human-in-the-Loop (HITL)** workflow for reviewing low-confidence responses before they are sent to customers.

---

# 🚀 Features

- Multi-Agent Architecture using **LangGraph**
- Automatic ticket classification and routing
- Specialized Billing, Technical, and General Support agents
- Retrieval-Augmented Generation (RAG)
- Semantic search with ChromaDB
- HuggingFace Embeddings (`all-MiniLM-L6-v2`)
- Confidence scoring
- Human-in-the-Loop review
- Interactive Streamlit interface
- Modular and scalable architecture

---

# 🏗️ Architecture

```
                    Customer Support Ticket
                               │
                               ▼
                      Ticket Analysis
                               │
                               ▼
                         Router Node
              ┌────────────────┼────────────────┐
              ▼                ▼                ▼
       Billing Agent    Technical Agent   General Agent
              │                │                │
              ▼                ▼                ▼
      Billing Retriever Technical Retriever General Retriever
              │                │                │
              └────────────────┼────────────────┘
                               ▼
                        Aggregator Node
                               │
                               ▼
                    Confidence Evaluation
                               │
                Confidence < Threshold ?
                    ┌──────────┴──────────┐
                    ▼                     ▼
             Human Review         Final Response
```

---

# 📂 Project Structure

```text
customer-support-agent/
│
├── app.py
├── graph.py
├── config.py
├── router.py
├── state.py
│
├── nodes/
├── prompts/
├── models/
├── scripts/
│
├── vectorstores/
│
├── requirements.txt
├── README.md
└── .env.example
```

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| LangGraph | Multi-Agent Workflow |
| LangChain | Prompt Management |
| ChromaDB | Vector Database |
| HuggingFace Embeddings | Semantic Search |
| Streamlit | User Interface |
| Groq/OpenAI | Large Language Model |
| Pandas | Dataset Processing |

---

# ⚙️ How It Works

1. User submits a customer support ticket.
2. The Intake Agent analyzes the ticket.
3. The Router determines the appropriate support category.
4. The corresponding specialist agent retrieves relevant information from the vector database.
5. The LLM generates a context-aware response using the retrieved knowledge.
6. A confidence score is calculated.
7. If the confidence score is below the threshold, the workflow pauses for human review.
8. The reviewed response is returned to the customer.

---

# 🔍 Retrieval-Augmented Generation (RAG)

Instead of relying solely on the language model, the application retrieves relevant support documents before generating a response.

```
Customer Query
      │
      ▼
Embedding Model
      │
      ▼
Query Embedding
      │
      ▼
Chroma Similarity Search
      │
      ▼
Top-K Documents
      │
      ▼
Language Model
      │
      ▼
Grounded Response
```

---

# 💬 Example

### Input

```
I was charged twice for my monthly subscription.
```

### Output

```
Category : Billing

Retrieved Documents : 3

Confidence : 0.94

Response:

We apologize for the duplicate charge.
Our billing team will investigate the transaction and
process a refund if an additional charge is confirmed.
```

---

# 📊 Dataset

This project uses a multilingual customer support ticket dataset containing **28,587 customer support tickets** across multiple categories including:

- Billing & Payments
- Technical Support
- Product Support
- Customer Service
- IT Support
- Returns & Exchanges
- General Inquiry
- Sales & Pre-Sales

---

# ▶️ Installation

```bash
git clone https://github.com/<your-username>/AI-Customer-Support-Agent.git

cd AI-Customer-Support-Agent

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_api_key

# OR

OPENAI_API_KEY=your_api_key
```

---

# ▶️ Run the Application

First, generate the vector database:

```bash
python scripts/create_vectorstore.py
```

Then launch the application:

```bash
streamlit run app.py
```


# 🔮 Future Improvements

- Conversation Memory
- Hybrid Search (BM25 + Vector Search)
- Authentication
- Docker Support
- Analytics Dashboard
- Cloud Deployment
- Multi-language Support

---

# 👨‍💻 Author

**Hanuman Babji Gudivada**

If you found this project useful, consider giving it a ⭐ on GitHub.
