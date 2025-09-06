import psycopg2

def get_db_connection():
    return psycopg2.connect(
        dbname="Gestion de livres",
        user="postgres",
        password="chaimae",
        host="localhost",
        port="5432"
    )

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS livres (
        id SERIAL PRIMARY KEY,
        titre VARCHAR(255) NOT NULL,
        auteur VARCHAR(255) NOT NULL,
        annee INT
    )
    """)
    conn.commit()
    cursor.close()
    conn.close()

# Initialize database
init_db()
