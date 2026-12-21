
# AI StudyMate - Planning Report

## 1. Problem Statement

Students often face difficulties while studying large PDF documents.
Finding important information, understanding difficult topics,
preparing quizzes, and tracking learning progress takes time.

AI StudyMate aims to solve these problems through an
AI-powered document learning application.

## 2. Project Objectives

- Allow students to upload study PDF documents.
- Answer questions based on uploaded documents.
- Display source file names and page numbers.
- Explain difficult topics in simple language.
- Generate topic-wise summaries.
- Create quizzes and flashcards.
- Track quiz scores and identify weak topics.

## 3. Target Users

- College students
- School students
- Competitive exam aspirants
- Students who study using PDF materials

## 4. Project Scope

The application will provide six main modules:

1. PDF Document Processing
2. Source-Based Question Answering
3. Summaries and Explanations
4. Quiz Generation
5. Flashcard Generation
6. Learning Progress Tracking

## 5. Expected Outputs

- Answers with PDF source references and page numbers.
- Topic-wise summaries and revision notes.
- MCQ quizzes with explanations.
- Interactive flashcards.
- Quiz scores and weak-topic reports.

The application must not guess answers.
If information is unavailable in the uploaded PDF,
it must clearly inform the student.

---

## 6. Tools and Technologies

### 6.1 Programming Language
Python:
Used for backend development, document processing,
AI integration, and application logic.

### 6.2 Frontend Framework
Streamlit:
Used to create an interactive web application
for uploading PDFs and interacting with AI.

### 6.3 PDF Processing
PyMuPDF:
Used to extract text and page numbers
from uploaded PDF documents.

### 6.4 Embedding Model
Sentence Transformers:
Used to convert document chunks and student
questions into numerical vector representations.

### 6.5 Vector Database
ChromaDB:
Used to store document embeddings and
retrieve relevant text chunks.

### 6.6 Large Language Model
Google Gemini API:
Used to generate document-based answers,
simple explanations, summaries, quizzes,
and flashcards.

### 6.7 Progress Database
SQLite:
Used to store quiz scores, student progress,
and topic-wise weak areas.

### 6.8 Environment Management
Python Virtual Environment:
Used to manage project dependencies separately.

Python-dotenv:
Used to load API credentials securely
from environment variables.

### 6.9 Version Control
Git and GitHub:
Used to track code changes and maintain
the project source code.

### Technology Selection Summary

The selected technologies are suitable for
building a beginner-friendly document-based
AI learning application.

The system will use retrieval-based question
answering to ensure that responses are grounded
in uploaded PDF content.

## 7. Team and Timeline

### Team Structure
This is an individual project developed by G Anil Kumar.

Responsibilities:
- Project Planning and Documentation
- Python Development
- PDF Processing
- Gemini API Integration
- Database Management
- Testing and Debugging
- GitHub Management

### 30-Day Development Timeline

| Days | Tasks |
|---|---|
| 1-3 | Project setup and planning |
| 4-7 | PDF upload and text extraction |
| 8-11 | Text chunking and embeddings |
| 12-15 | ChromaDB and retrieval |
| 16-19 | Gemini API integration and Q&A |
| 20-22 | Summaries and explanations |
| 23-25 | Quiz and flashcards |
| 26-27 | Learning progress tracking |
| 28-29 | Testing and bug fixing |
| 30 | Final demo and documentation |

### Expected Challenges
- PDF text extraction errors
- Accurate page number citations
- Gemini API integration
- Preventing unsupported answers
- Database integration
