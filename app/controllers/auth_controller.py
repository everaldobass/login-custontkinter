import sqlite3
from passlib.hash import pbkdf2_sha256

class AuthController:
    def login(self, email, senha):
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        # Buscamos a senha hash associada ao e-mail
        cursor.execute("SELECT senha FROM usuarios WHERE email = ?", (email,))
        result = cursor.fetchone()
        conn.close()
        
        # Verificamos se o usuário existe e se a senha confere
        if result and pbkdf2_sha256.verify(senha, result[0]):
            return True
        return False


    def salvar_usuario(self, nome, usuario, email, senha):
        senha_hash = pbkdf2_sha256.hash(senha)
        try:
            conn = sqlite3.connect('sistema.db')
            cursor = conn.cursor()
            cursor.execute("INSERT INTO usuarios (nome, usuario, email, senha) VALUES (?, ?, ?, ?)",
                           (nome, usuario, email, senha_hash))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            print("Erro: Usuário ou E-mail já cadastrado.")
            return False
        finally:
            conn.close()



    def listar_usuarios(self):
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, usuario, email, data_registro FROM usuarios")
        dados = cursor.fetchall()
        conn.close()
        return dados



    def atualizar_usuario(self, id_user, nome, usuario, email, senha=None):
        try:
            conn = sqlite3.connect('sistema.db')
            cursor = conn.cursor()
            
            if senha: # Se uma nova senha foi digitada, gera novo hash
                senha_hash = pbkdf2_sha256.hash(senha)
                cursor.execute("""
                    UPDATE usuarios 
                    SET nome=?, usuario=?, email=?, senha=? 
                    WHERE id=?""", (nome, usuario, email, senha_hash, id_user))
            else: # Mantém a senha atual
                cursor.execute("""
                    UPDATE usuarios 
                    SET nome=?, usuario=?, email=? 
                    WHERE id=?""", (nome, usuario, email, id_user))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao atualizar: {e}")
            return False
        finally:
            conn.close()



    def deletar_usuario(self, id_user):
        try:
            conn = sqlite3.connect('sistema.db')
            cursor = conn.cursor()
            cursor.execute("DELETE FROM usuarios WHERE id=?", (id_user,))
            conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao deletar: {e}")
            return False
        finally:
            conn.close()
