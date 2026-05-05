# 🤖 SARA — Smart AI Personal Assistant for Students

**Overview**

SARA (Smart AI Responsive Assistant) is a personalized AI assistant designed specifically for students. It helps manage daily tasks, generate structured study material, and act as an interactive knowledge assistant — all within a simple web interface.

The goal of this project is to go beyond a basic chatbot and build a **usable AI system** that assists throughout a student's day.

---

## Features

### 1. AI Chat Assistant

* Natural conversation using LLMs (Gemini/OpenAI)
* Answers questions across domains
* Personalized responses based on user preferences

---

### 2. Study Mode (Core Feature)

Upload syllabus or notes → SARA generates:

*  Topic-wise breakdown
*  Detailed explanations 
*  Key points for quick revision
*  Important exam questions

Structured output is rendered as interactive expandable sections.

---

### 3. Task Management

* Add tasks using natural language:

  * Example: *"Remind me to study OS tomorrow"*
* View pending tasks
* Daily planning with **Start My Day**

---

### 4. Start My Day

* Displays all pending tasks
* Generates an AI-powered daily plan

---

### 5. Modular Architecture

* Clean separation of:

  * LLM handling
  * Routing logic
  * Features (tasks, study)
  * Utilities

---

## Tech Stack

| Category        | Technology           |
| --------------- | -------------------- |
| Language        | Python               |
| Framework       | Streamlit            |
| AI Models       | Gemini / OpenAI APIs |
| Data Handling   | JSON                 |
| Version Control | Git & GitHub         |

---

## Project Structure

```bash
SARA/
│
├── app.py                  # Main Streamlit app
│
├── core/
│   ├── llm.py              # LLM API interaction
│   └── router.py           # Input routing (task vs chat)
│
├── features/
│   ├── tasks.py            # Task management logic
│   └── study.py            # Study material generation
│
├── utils/
│   └── helpers.py          # Memory handling, utilities
│
├── data/
│   └── memory.json         # Stores preferences/tasks
│
└── README.md
```

---

## ⚙️ Installation & Setup

### Clone the repository

```bash
git clone https://github.com/zcacwork/SARA.git
cd SARA
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### Add API Key

Create a `.env` file:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

or for OpenAI:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

### Run the app

```bash
streamlit run app.py
```

---

##  Usage:

### Chat

Type anything in the chat box:

* Ask questions
* Get explanations
* General AI assistance

---

### 📎 Study Mode

1. Click **Upload Study Material**
2. Upload `.txt` file
3. Get structured study content instantly

---

### Add Task

Type:

```
Remind me to complete assignment
```

---

### Start My Day

Click button → view tasks + AI-generated plan

---

## Key Concepts Implemented

* Prompt Engineering for structured JSON output
* LLM response parsing and sanitization
* Stateful chat using Streamlit session
* Modular backend design
* UI/UX optimization within Streamlit constraints

---

## Limitations

* Requires API usage (cost dependent)
* Streamlit UI has limited customization (no true chat-input attachments)
* JSON parsing depends on model response consistency

---

## Future Improvements

* ✅ Interactive Q&A per topic
* ✅ Voice assistant integration
* ✅ PDF support for study material
* ✅ Mobile app version
* ✅ Local LLM support (offline mode)


SARA aims to be:

> **A daily AI companion tailored for student workflows**

---

## 🙌 Author

**Priyanshu Kumar Jangir**
B.Tech CSE (3rd Year)

---

## ⭐ Show your support

If you like this project:

* Star ⭐ the repo
* Share it on LinkedIn
* Give feedback

---

## 📬 Contact

Feel free to connect for collaboration or suggestions through my mail or linkedin.
