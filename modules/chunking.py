def split_text_into_chunks(text, chunk_size=500, overlap=100):
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def create_pdf_chunks(pdf_pages):
    all_chunks = []

    for page_data in pdf_pages:
        page_number = page_data["page"]
        page_text = page_data["text"]

        page_chunks = split_text_into_chunks(page_text)

        for index, chunk_text in enumerate(page_chunks):
            all_chunks.append({
                "id": f"page_{page_number}_chunk_{index}",
                "text": chunk_text,
                "metadata": {
                    "page": page_number
                }
            })

    return all_chunks