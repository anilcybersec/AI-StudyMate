from modules.vector_store import store_chunks, search_chunks
import streamlit as st
import pymupdf
import re
import random
from collections import Counter

from modules.chunking import create_pdf_chunks
from modules.vector_store import store_chunks
# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

defaults = {
    "pdf_pages": [],
    "file_name": "",
    "processed": False,
    "questions": [],
    "quiz_score": None,
    "quiz_attempted": False,
    "topics_covered": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- HELPER FUNCTIONS ----------------

STOP_WORDS = {
    "the", "and", "that", "this", "with", "from",
    "have", "will", "which", "their", "there",
    "what", "when", "where", "while", "were",
    "been", "being", "into", "about", "also",
    "than", "then", "them", "they", "these",
    "those", "your", "such", "some", "more",
    "most", "very", "using", "used", "each",
    "only", "other", "after", "before", "because",
    "should", "would", "could", "must", "does",
    "page", "chapter", "figure", "example"
}


def split_sentences(text):
    sentences = re.split(r'(?<=[.!?])\s+', text)

    return [
        s.strip()
        for s in sentences
        if len(s.split()) >= 7
    ]


def find_relevant_text(question, pages):
    question_words = {
        w.lower()
        for w in re.findall(r'\b[a-zA-Z]{3,}\b', question)
        if w.lower() not in STOP_WORDS
    }

    results = []

    for page in pages:
        for sentence in split_sentences(page["text"]):
            sentence_words = {
                w.lower()
                for w in re.findall(r'\b[a-zA-Z]{3,}\b', sentence)
            }

            score = len(question_words & sentence_words)

            if score > 0:
                results.append({
                    "text": sentence,
                    "page": page["page"],
                    "score": score
                })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:3]


def generate_summary(pages):
    all_sentences = []

    for page in pages:
        sentences = split_sentences(page["text"])

        for sentence in sentences:
            all_sentences.append({
                "text": sentence,
                "page": page["page"]
            })

    return all_sentences[:8]


def generate_mcqs(pages, count=10):
    all_sentences = []

    for page in pages:
        for sentence in split_sentences(page["text"]):
            all_sentences.append({
                "text": sentence,
                "page": page["page"]
            })

    words = []

    for item in all_sentences:
        found = re.findall(
            r'\b[A-Za-z]{5,}\b',
            item["text"]
        )

        words.extend([
            word for word in found
            if word.lower() not in STOP_WORDS
        ])

    word_counts = Counter(w.lower() for w in words)

    if len(word_counts) < 4:
        return []

    questions = []
    used_answers = set()

    for item in all_sentences:
        sentence = item["text"]

        candidates = re.findall(
            r'\b[A-Za-z]{5,}\b',
            sentence
        )

        candidates = [
            word for word in candidates
            if word.lower() not in STOP_WORDS
            and word.lower() in word_counts
            and word.lower() not in used_answers
        ]

        if not candidates:
            continue

        candidates.sort(
            key=lambda w: word_counts[w.lower()],
            reverse=True
        )

        answer = candidates[0]

        distractors = [
            word for word, frequency in word_counts.most_common(30)
            if word.lower() != answer.lower()
            and word.lower() not in STOP_WORDS
        ]

        distractors = list(dict.fromkeys(distractors))

        if len(distractors) < 3:
            continue

        options = [answer] + random.sample(distractors, 3)
        random.shuffle(options)

        question_text = re.sub(
            r'\b' + re.escape(answer) + r'\b',
            "________",
            sentence,
            count=1,
            flags=re.IGNORECASE
        )

        questions.append({
            "question": question_text,
            "options": options,
            "answer": answer,
            "page": item["page"],
            "explanation": (
                f"The original PDF sentence contains the answer: {answer}."
            )
        })

        used_answers.add(answer.lower())

        if len(questions) >= count:
            break

    return questions


# ---------------- SIDEBAR ----------------

st.sidebar.title("📚 AI StudyMate")
st.sidebar.write("Your Learning Companion")

st.sidebar.subheader("Upload your PDF")

uploaded_file = st.sidebar.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file:
    st.sidebar.info(f"Selected: {uploaded_file.name}")

    if st.sidebar.button(
        "Process Document",
        use_container_width=True
    ):
        try:
            document = pymupdf.open(
                stream=uploaded_file.getvalue(),
                filetype="pdf"
            )

            pages = []

            for page_number, page in enumerate(
                document,
                start=1
            ):
                page_text = page.get_text().strip()

                if page_text:
                    pages.append({
                        "page": page_number,
                        "text": page_text
                    })

            document.close()

            if pages:
                st.session_state.pdf_pages = pages
                st.session_state.file_name = uploaded_file.name
                st.session_state.processed = True
                st.session_state.questions = []
                st.session_state.quiz_score = None
                st.session_state.quiz_attempted = False

                chunks = create_pdf_chunks(pages)
                store_chunks(chunks)

                st.sidebar.success("PDF processed successfully!")
                st.rerun()

            else:
                st.sidebar.error(
                    "No readable text found in this PDF."
                )

        except Exception as e:
            st.sidebar.error(f"PDF processing error: {e}")


if st.session_state.processed:
    st.sidebar.success(
        f"Processed: {st.session_state.file_name}"
    )

    st.sidebar.write(
        f"Total pages: {len(st.session_state.pdf_pages)}"
    )
else:
    st.sidebar.warning("No document processed yet.")


# ---------------- MAIN PAGE ----------------

st.title("📚 AI StudyMate")
st.caption("Upload • Learn • Practice • Improve")

if not st.session_state.processed:
    st.info(
        "Upload and process a PDF from the sidebar to get started."
    )

# ---------------- TABS ----------------

chat_tab, summary_tab, quiz_tab, progress_tab = st.tabs([
    "💬 Chat Q&A",
    "📝 Summary",
    "🎯 Quiz",
    "📊 Progress Dashboard"
])


# ---------------- CHAT TAB ----------------
# ---------------- CHAT TAB ----------------

with chat_tab:
    st.header("Ask Questions About Your PDF")

    if not st.session_state.processed:
        st.info("Please upload and process a PDF first.")

    else:
        question = st.text_input(
            "Ask a question about your notes",
            key="chat_question"
        )

        if st.button("Find Answer"):
            if question.strip():

                results = search_chunks(question, top_k=3)

                documents = results.get("documents", [[]])[0]
                metadatas = results.get("metadatas", [[]])[0]

                if documents:
                    st.subheader("Relevant information")

                    for document, metadata in zip(documents, metadatas):
                        st.write(document)
                        st.caption(
                            f"Source: PDF Page {metadata['page']}"
                        )
                        st.divider()

                else:
                    st.warning(
                        "No matching information found in the PDF."
                    )

            else:
                st.warning("Please enter a question.")


# ---------------- SUMMARY TAB ----------------

with summary_tab:
    st.header("📝 Document Summary")

    if not st.session_state.processed:
        st.info("Upload and process a PDF first.")

    else:
        st.write(
            "Create a basic extractive summary from your PDF."
        )

        if st.button("Generate Summary"):
            summary = generate_summary(
                st.session_state.pdf_pages
            )

            st.session_state.summary = summary

        if "summary" in st.session_state:
            st.subheader("Your Summary")

            for item in st.session_state.summary:
                st.write("• " + item["text"])
                st.caption(
                    f"Source: Page {item['page']}"
                )


# ---------------- QUIZ TAB ----------------

with quiz_tab:
    st.header("🎯 Practice Quiz")

    st.write(
        "Generate rule-based questions from your uploaded PDF."
    )

    if not st.session_state.processed:
        st.info("Upload and process a PDF first.")

    else:
        if st.button("Generate MCQs"):
            st.session_state.questions = generate_mcqs(
                st.session_state.pdf_pages,
                count=10
            )

            st.session_state.quiz_score = None
            st.session_state.quiz_attempted = False

        questions = st.session_state.questions

        if questions:
            st.caption(
                f"{len(questions)} questions generated from PDF text."
            )

            with st.form("quiz_form"):
                selected_answers = []

                for index, q in enumerate(questions):
                    st.subheader(f"Question {index + 1}")

                    st.write(
                        q["question"]
                    )

                    selected = st.radio(
                        "Select your answer:",
                        q["options"],
                        key=f"answer_{index}"
                    )

                    selected_answers.append(selected)

                    st.caption(
                        f"Source: PDF Page {q['page']}"
                    )

                    st.divider()

                submitted = st.form_submit_button(
                    "Submit Quiz"
                )

            if submitted:
                score = 0

                for q, selected in zip(
                    questions,
                    selected_answers
                ):
                    if selected.lower() == q["answer"].lower():
                        score += 1

                st.session_state.quiz_score = score
                st.session_state.quiz_attempted = True

            if st.session_state.quiz_attempted:
                score = st.session_state.quiz_score

                st.success(
                    f"Your Score: {score}/{len(questions)}"
                )

                st.subheader("Answer Review")

                for index, q in enumerate(questions):
                    st.write(
                        f"Question {index + 1}: {q['answer']}"
                    )

                    st.write(q["explanation"])

                    st.caption(
                        f"Source: PDF Page {q['page']}"
                    )

        else:
            st.info(
                "Click Generate MCQs to create questions from your PDF."
            )


# ---------------- PROGRESS DASHBOARD ----------------

with progress_tab:
    st.header("📊 Learning Progress Dashboard")

    if not st.session_state.processed:
        st.info("Process a PDF to view your learning progress.")

    else:
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "PDF Pages",
                len(st.session_state.pdf_pages)
            )

        with col2:
            st.metric(
                "Questions Generated",
                len(st.session_state.questions)
            )

        with col3:
            score = st.session_state.quiz_score

            st.metric(
                "Quiz Score",
                f"{score}/{len(st.session_state.questions)}"
                if score is not None
                else "Not attempted"
            )

        st.subheader("Document Information")

        st.write(
            f"**File:** {st.session_state.file_name}"
        )

        st.write(
            f"**Pages processed:** {len(st.session_state.pdf_pages)}"
        )

        if st.session_state.quiz_attempted:
            st.subheader("Quiz Result")

            total = len(st.session_state.questions)
            score = st.session_state.quiz_score

            st.progress(score / total if total else 0)

            st.write(
                f"Correct answers: {score}"
            )

            st.write(
                f"Incorrect answers: {total - score}"
            )

        else:
            st.info("Complete a quiz to see your score.")
            
# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "AI StudyMate | Current version uses local, rule-based "
    "text processing. It does not use an AI model."
)
