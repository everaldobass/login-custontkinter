import sqlite3
from passlib.hash import pbkdf2_sha256

def init_db():
    conn = sqlite3.connect('sistema.db')
    cursor = conn.cursor()
    
    # Tabela de Usuários
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            usuario TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            data_registro DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Criar admin padrão se não existir
    cursor.execute("SELECT * FROM usuarios WHERE usuario = 'admin'")
    if not cursor.fetchone():
        senha_hash = pbkdf2_sha256.hash("admin123")
        cursor.execute("INSERT INTO usuarios (nome, usuario, email, senha) VALUES (?, ?, ?, ?)",
                       ("Administrador", "admin", "admin@email.com", senha_hash))
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
