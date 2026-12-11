# 🔗 Multi-Step LLM Chain

A practical Generative AI project built using **Python, LangChain, Google Gemini, and Streamlit**.

This project demonstrates how multiple LLM operations can be connected to create an automated AI workflow.

## 📌 About the Project

A Multi-Step LLM Chain application that transforms a simple user topic into a polished article through four connected AI operations.

Instead of asking an LLM to perform everything in one prompt, this application divides the task into smaller steps.

## 📚 What I Learned Today

Today, I learned **LangChain Fundamentals** and understood how LangChain helps developers build applications powered by Large Language Models (LLMs).

### Concepts I Learned and Applied

- What is LangChain?
- LLMs and how to integrate them into applications.
- Prompt Templates.
- Output Parsers.
- Sequential LLM Chains.
- LangChain Expression Language (LCEL).
- RunnablePassthrough.
- Connecting multiple LLM operations.
- Passing outputs from one chain to another.

### 💡 How I Applied My Learning

After understanding LangChain fundamentals, I applied those concepts by developing this Multi-Step LLM Chain project.

I created a workflow where each LLM operation depends on the output of the previous operation.

## ⚙️ Project Workflow

| Step | Operation | Description |
|---|---|---|
| 1 | Outline Generation | Generates an article outline. |
| 2 | Draft Generation | Creates an article using the outline. |
| 3 | Content Review | Reviews the draft and identifies improvements. |
| 4 | Final Polishing | Generates the final improved article. |

## 🏗️ Architecture

```text
        USER INPUT
             |
             v
      OUTLINE GENERATION
             |
             v
       DRAFT GENERATION
             |
             v
        CONTENT REVIEW
             |
             v
        FINAL POLISHING
             |
             v
        FINAL ARTICLE
```

## 🛠️ Technologies Used

- Python
- LangChain
- Google Gemini API
- Streamlit
- Python-dotenv

## 📂 Project Structure

```text
multi-step-llm-chain/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🚀 Installation and Execution

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/multi-step-llm-chain.git
```

**2. Navigate into the project**

```bash
cd multi-step-llm-chain
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure API key**

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key
```

**5. Run the application**

```bash
streamlit run main.py
```

## 🎯 Learning Outcome

Through this project, I understood how to:

- Build LLM-powered applications using LangChain.
- Create reusable prompt templates.
- Connect multiple LLM chains.
- Design sequential AI workflows.
- Pass data between different AI operations.
- Build a practical Generative AI application.

## 👨‍💻 About Me

**Likhith R**

5th Semester – Information Science and Engineering (ISE)

Don Bosco Institute of Technology (DBIT), Bengaluru.

Currently learning and building projects in:

- Artificial Intelligence
- Generative AI
- Large Language Models (LLMs)
- Python
- LangChain

**My goal:** To become an AI Engineer and secure a good internship by continuously learning, implementing concepts, and building real-world projects.

---

⭐ If you find this project useful, consider giving it a star!
