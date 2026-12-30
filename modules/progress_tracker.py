import sqlite3

DB_NAME = "study_progress.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            score INTEGER,
            total_questions INTEGER,
            weak_topics TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_quiz_result(score, total_questions, weak_topics):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO quiz_scores
        (score, total_questions, weak_topics)
        VALUES (?, ?, ?)
    """, (score, total_questions, weak_topics))

    conn.commit()
    conn.close()


def get_quiz_results():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT score, total_questions, weak_topics
        FROM quiz_scores
        ORDER BY id DESC
    """)

    results = cursor.fetchall()
    conn.close()

    return results


create_database()