
# AI StudyMate - System Architecture

## Architecture Flowchart

```mermaid
flowchart TD
    A["Student"] --> B["Streamlit Web Interface"]
    B --> C["PDF Upload"]
    C --> D["PDF Text Extraction - PyMuPDF"]
    D --> E["Text Chunking"]
    E --> F["Generate Embeddings"]
    F --> G["ChromaDB Vector Storage"]

    H["Student Question"] --> I["Question Embedding"]
    I --> J["Similarity Search"]
    G --> J
    J --> K["Retrieve Relevant Chunks"]
    K --> L["LLM API"]
    L --> M["Source-Based Answer with Page Numbers"]
    M --> B

    K --> N["Topic Summaries"]
    K --> O["Quiz Generator"]
    K --> P["Flashcard Generator"]

    O --> Q["Quiz Results"]
    Q --> R["Topic-wise Weak Area Analysis"]
    R --> S["SQLite Progress Database"]
    S --> B
```

## Main Modules

1. PDF Document Processing
2. Source-Based Question Answering
3. Summaries and Explanations
4. Quiz Generation
5. Flashcard Generation
6. Learning Progress Tracking

## Technology Stack

- Python
- Streamlit
- PyMuPDF
- Sentence Transformers
- ChromaDB
- LLM API
- SQLite
