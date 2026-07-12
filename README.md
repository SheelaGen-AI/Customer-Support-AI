# 🤖 AI Customer Support Portal

## Enterprise AI Customer Support System using CrewAI + RAG + Streamlit

---

# 📌 Project Overview

The AI Customer Support Portal is an enterprise-grade customer support solution developed for **Sheela Technology Private Limited**.

The application combines **CrewAI Agents**, **Retrieval Augmented Generation (RAG)**, **FAISS Vector Database**, **OpenAI GPT-4o-mini**, and **Live Web Search** to provide intelligent customer support.

The system always searches the internal company knowledge base first. If the required information is unavailable, it automatically performs a web search and returns a validated response.

---

# 🚀 Key Features

- Enterprise Streamlit Dashboard
- AI Customer Support Chat Interface
- CrewAI Multi-Agent Architecture
- Retrieval Augmented Generation (RAG)
- FAISS Vector Search
- OpenAI GPT-4o-mini Integration
- Live Web Search
- Knowledge Base Search
- Quick Action Buttons
- New Chat
- Chat History
- Download Customer Logs
- Google Sheets Logging
- Enterprise Dashboard
- Session Statistics
- Responsive UI
- Professional Enterprise Theme

---

# 🏗 Project Architecture

```
                         User
                           │
                           ▼
               Streamlit Enterprise UI
                           │
                           ▼
                 Customer Question
                           │
                           ▼
                Customer Support Crew
                           │
          ┌────────────────┴────────────────┐
          │                                 │
          ▼                                 ▼
 Knowledge Base Agent             Web Search Agent
          │                                 │
          ▼                                 ▼
      FAISS Vector DB             Internet Search
          │                                 │
          └──────────────┬──────────────────┘
                         ▼
               Support Manager Agent
                         │
                         ▼
                 Final AI Response
                         │
                         ▼
         Google Sheets + Chat History + UI
```

---

# 📂 Project Structure

```
Customer-Support-AI
│
├── assets/
│      company.png
│      robot.png
│
├── components/
│      chat_ui.py
│      dashboard.py
│      header.py
│      quick_actions.py
│      sidebar.py
│      welcome.py
│
├── crew/
│      agents.py
│      customer_support_crew.py
│      tasks.py
│
├── knowledge_base/
│      company_documents/
│            FAQs.txt
│            Warranty_Policy.txt
│            Return_Policy.txt
│            Shipping_Policy.txt
│            Product_Catalog.txt
│            Contact_Support.txt
│            Track_Order.txt
│
├── tools/
│      rag_tool.py
│      web_search_tool.py
│
├── logs/
│
├── app.py
├── main.py
├── google_sheet.py
├── google_sheet_reader.py
├── google_credentials.json
├── requirements.txt
├── README.md
└── .env
```

---

# 🧠 Application Workflow

```
Customer asks Question
            │
            ▼
Customer Support Crew
            │
            ▼
Search Knowledge Base
            │
            ├──────── Found
            │             │
            │             ▼
            │      Return Answer
            │
            └──────── Not Found
                          │
                          ▼
                   Perform Web Search
                          │
                          ▼
                  Generate Final Response
                          │
                          ▼
               Display Response to User
                          │
                          ▼
               Save Conversation Logs
                          │
                          ▼
                   Google Sheets
```

---

# 🤖 CrewAI Agents

## 1. Knowledge Base Specialist

Responsibilities

- Search company documents
- Retrieve accurate answers
- Use FAISS Vector Database
- Never hallucinate answers

---

## 2. Web Research Specialist

Responsibilities

- Search the Internet
- Retrieve reliable information
- Validate external sources
- Summarize findings

---

## 3. Customer Support Manager

Responsibilities

- Coordinate both agents
- Decide best response
- Produce final customer answer

---

# 📚 Knowledge Base

The knowledge base contains company documents such as:

- FAQs
- Warranty Policy
- Return Policy
- Shipping Policy
- Product Catalog
- Contact Support
- Track Order

The documents are converted into embeddings and indexed using FAISS for semantic search.

---

# ⚙️ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| Streamlit | User Interface |
| CrewAI | Multi-Agent Framework |
| OpenAI GPT-4o-mini | Large Language Model |
| OpenAI Embeddings | Text Embeddings |
| FAISS | Vector Database |
| Google Sheets API | Conversation Logging |
| gspread | Google Sheet Integration |
| python-dotenv | Environment Variables |
| Pandas | Data Processing |

---

# 📦 Python Packages Used

```
streamlit
crewai
openai
faiss-cpu
langchain
langchain-community
langchain-openai
langchain-text-splitters
python-dotenv
pandas
numpy
gspread
google-auth
pypdf
requests
tiktoken
```

---

# 🔄 Functional Modules

## Module 1

Enterprise Dashboard

- AI Status
- Session Statistics
- Dashboard Cards

---

## Module 2

Customer Chat

- Chat Window
- AI Responses
- Welcome Screen

---

## Module 3

Knowledge Base

- Semantic Search
- FAISS Retrieval
- Company Documents

---

## Module 4

CrewAI Agents

- Knowledge Agent
- Web Agent
- Support Agent

---

## Module 5

Quick Actions

- FAQs
- Warranty
- Refund
- Shipping
- Product Catalog
- Contact Support
- Track Order
- Email Support

---

## Module 6

Sidebar Features

- Home
- New Chat
- Chat History
- Download Customer Logs

---

## Module 7

Google Sheets

- Save Customer Questions
- Save AI Responses
- Download Logs

---

# 📊 Google Sheets Logging

Each interaction is stored with

- Timestamp
- Customer Question
- Final Answer
- Source
- RAG Used
- Web Search Used

---

# 🔐 Environment Variables

Create a `.env` file

```
OPENAI_API_KEY=your_openai_api_key

OPENAI_MODEL=gpt-4o-mini

EMBEDDING_MODEL=text-embedding-3-small

FAISS_INDEX_PATH=knowledge_base/faiss_index

GOOGLE_SHEET_NAME=AI Customer Support Logs

GOOGLE_CREDENTIALS_FILE=google_credentials.json

LOG_FILE=logs/customer_support_log.txt

CONFIDENCE_THRESHOLD=0.75
```

---

# ▶️ Installation

Clone the repository

```
git clone <repository-url>
```

Create virtual environment

```
python -m venv venv
```

Activate environment

Windows

```
venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

Run application

```
streamlit run app.py
```

---

# 📈 Future Enhancements

- User Authentication
- Multi-language Support
- Voice-based Customer Support
- Sentiment Analysis
- CRM Integration
- Ticket Generation
- Email Notifications
- Analytics Dashboard

---

# 👩‍💻 Developed By

**Sheela Senthil**

Enterprise AI Developer

Sheela Technology Private Limited

---
