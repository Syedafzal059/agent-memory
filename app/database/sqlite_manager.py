import sqlite3


DB_PATH = "memory.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories (
        id TEXT PRIMARY KEY,
        user_id TEXT,
        memory_type TEXT,
        content TEXT,
        summary TEXT,
        importance REAL,
        vector_id INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        last_accessed TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()



import uuid


def insert_memory(
    user_id,
    memory_type,
    content,
    summary,
    importance,
    vector_id=None
):
    conn = get_connection()

    cursor = conn.cursor()

    memory_id = str(uuid.uuid4())

    cursor.execute("""
    INSERT INTO memories (
        id,
        user_id,
        memory_type,
        content,
        summary,
        importance,
        vector_id,
        last_accessed
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
    """, (
        memory_id,
        user_id,
        memory_type,
        content,
        summary,
        importance,
        vector_id
    ))

    conn.commit()
    conn.close()

    return memory_id

def get_memory_by_id(memory_id):
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM memories
    WHERE id = ?
    """, (memory_id,))

    row = cursor.fetchone()

    conn.close()

    if row is None:
        return None

    return dict(row)


if __name__=="__main__":
    conn = get_connection()
    print(conn)
    conn.close()
    initialize_database()
    print("Database initialized")
    memory_id = insert_memory(
    user_id="user_1",
    memory_type="preference",
    content="User prefers Python",
    summary="Prefers Python",
    importance=0.9
    )

    print(memory_id)
    memory = get_memory_by_id(memory_id)

    print(memory)