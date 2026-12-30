
import re
from modules.vector_store import search_chunks

FALLBACK_MESSAGE = "Sorry, this is not in the uploaded notes."

STOP_WORDS = {
    "what", "is", "are", "the", "a", "an", "of",
    "in", "on", "for", "to", "how", "does", "do",
    "explain", "tell", "me", "about", "please",
    "can", "you", "this", "that", "from"
}


def get_keywords(text):
    words = re.findall(r"[a-zA-Z0-9]+", text.lower())
    return {
        word for word in words
        if word not in STOP_WORDS and len(word) > 1
    }


def retrieve_context(question, top_k=5):
    if not question or not question.strip():
        return []

    results = search_chunks(question, top_k=top_k)

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    question_words = get_keywords(question)
    context = []

    for document, metadata in zip(documents, metadatas):
        if not document or not document.strip():
            continue

        sentences = re.split(r"(?<=[.!?])\s+", document.strip())

        for sentence in sentences:
            sentence_words = get_keywords(sentence)
            matched = question_words.intersection(sentence_words)

            if matched:
                context.append({
                    "text": sentence.strip(),
                    "page": metadata.get("page", "Unknown"),
                    "score": len(matched)
                })

    context.sort(key=lambda item: item["score"], reverse=True)

    return context


def answer_from_pdf(question):
    context = retrieve_context(question)

    if not context or context[0]["score"] < 2:
        return {
            "answer": FALLBACK_MESSAGE,
            "sources": []
        }

    selected = context[:3]

    answer = "\n".join(
        item["text"] for item in selected
    )

    sources = list(dict.fromkeys(
        item["page"] for item in selected
    ))

    return {
        "answer": answer,
        "sources": sources
    }
