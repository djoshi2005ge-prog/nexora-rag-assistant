
# Nexora Technologies – AI-Powered RAG Assistant

An AI-powered Retrieval-Augmented Generation (RAG) application designed to help employees retrieve information from internal company documents through natural language questions.

##  Project Overview

This project aims to build an intelligent company knowledge assistant for a fictional organization, Nexora Technologies Pvt. Ltd.

Employees can ask questions about company policies, leave management, attendance, salary, benefits, IT guidelines, and other organizational information.

The application will retrieve relevant information from company documents and use a Large Language Model (LLM) to generate context-aware responses.

## Problem Statement

Organizations maintain multiple documents containing important information about company policies and employee guidelines.

Finding specific information across these documents can be time-consuming.

This project aims to simplify information retrieval by building a conversational AI assistant that can understand employee queries and provide relevant answers using internal documentation.

##  Project Objectives

- Build a document-based question-answering system.
- Process PDF and TXT documents.
- Implement semantic search using embeddings.
- Store and retrieve document vectors using a vector database.
- Generate context-aware answers using an LLM.
- Reduce hallucinations by grounding answers in retrieved documents.

##  Tech Stack

- **Language:** Python
- **LLM:** Google Gemini
- **Framework:** LangChain
- **Vector Database:** ChromaDB
- **Embeddings:** Google Generative AI Embeddings
- **Version Control:** Git and GitHub

##  Project Structure

```text
RAG Project Office/
│
├── Nexora_Company_Documents/
│   ├── 01_Company_Profile.txt
│   ├── 02_Employee_Handbook.txt
│   ├── 03_Leave_Policy.txt
│   ├── 04_Attendance_Policy.txt
│   ├── 05_HR_and_Employment_Policy.pdf
│   ├── 06_Salary_and_Benefits.pdf
│   ├── 07_IT_and_Information_Security.pdf
│   ├── 08_Performance_and_Promotion_Policy.pdf
│   ├── 09_Holiday_Calendar_2026.txt
│   └── 10_Employee_Directory.pdf
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

```

##  Sample Documents

The project uses 10 fictional company documents covering:

- Company profile
- Employee handbook
- Leave policy
- Attendance policy
- HR and employment policies
- Salary and benefits
- IT and information security
- Performance and promotion
- Holiday calendar
- Employee directory

##  Planned Features

- [ ] Load PDF and TXT documents.
- [ ] Split documents into manageable chunks.
- [ ] Generate embeddings.
- [ ] Store embeddings in ChromaDB.
- [ ] Retrieve relevant document chunks.
- [ ] Generate answers using Google Gemini.
- [ ] Provide source references for answers.
- [ ] Handle questions when relevant information is unavailable.
- [ ] Explore advanced RAG techniques.

##  Installation and Setup

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root.
5. Add your Google Gemini API key:

   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

6. Run the application:

   ```bash
   python main.py
   ```

##  Security

API keys and sensitive environment variables are stored locally in `.env` and excluded from version control using `.gitignore`.

##  Project Status

**Currently in development.**

This project is being developed incrementally, starting with a basic RAG pipeline and progressing towards advanced retrieval techniques.

##  Author

Developed as a hands-on AI engineering project to explore Retrieval-Augmented Generation, document retrieval, vector databases, and LLM application development.
