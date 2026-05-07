import customtkinter as ctk
from views.usuarios_view import UsuariosView

class DashboardView(ctk.CTk):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.title("Sistema - Dashboard")
        self.geometry("1024x600")

        ctk.CTkLabel(self, text="Painel de Controle", font=("Roboto", 24, "bold")).pack(pady=40)

        # Botão que chama a tela de usuários
        self.btn_usuarios = ctk.CTkButton(
            self, 
            text="Gerenciar Usuários", 
            command=self.abrir_usuarios,
            width=200,
            height=50
        )
        self.btn_usuarios.pack(pady=20)

        ctk.CTkButton(self, text="Sair", fg_color="red", command=self.quit).pack(pady=10)

    def abrir_usuarios(self):
        # Abre a Toplevel de usuários
        self.janela_usuarios = UsuariosView(self.controller)
        self.janela_usuarios.focus()
