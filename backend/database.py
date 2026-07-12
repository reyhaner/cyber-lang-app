import sqlite3

def get_db_connection():
    conn = sqlite3.connect("cyberlang.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Şema çakışmasını önlemek için eski tabloları temizliyoruz
    cursor.execute("DROP TABLE IF EXISTS users;")
    cursor.execute("DROP TABLE IF EXISTS vocabulary;")
    cursor.execute("DROP TABLE IF EXISTS grammar_examples;")
    
    # Kullanıcı tablosu
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            selected_path TEXT NOT NULL
        );
    """)
    
    # Kelime tablosu (Yeni siber senaryo kolonları eklendi)
    cursor.execute("""
        CREATE TABLE vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL,
            meaning TEXT NOT NULL,
            level TEXT NOT NULL,
            path_type TEXT NOT NULL,
            sample_sentence TEXT,
            sentence_translation TEXT
        );
    """)

    # Gramer tablosu
    cursor.execute("""
        CREATE TABLE grammar_examples (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic_name TEXT NOT NULL,
            path_type TEXT NOT NULL,
            english_sentence TEXT NOT NULL,
            turkish_translation TEXT NOT NULL
        );
    """)
    
    conn.commit()
    conn.close()
    print("[+] Veritabanı tabloları temizlendi ve sıfırdan oluşturuldu!")

if __name__ == "__main__":
    create_tables()
