import customtkinter as ctk
from tkinter import messagebox
from views.dashboard_view import DashboardView # Adicione este import

# 1. Importe a classe da tela de usuários no topo do arquivo
from views.usuarios_view import UsuariosView 


# Tela de Login de usuários
class LoginView(ctk.CTk):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.title("Login Sistema")
        self.geometry("400x450")

        ctk.CTkLabel(self, text="Sistema de Acesso", font=("Roboto", 24)).pack(pady=30)
        
        self.email_entry = ctk.CTkEntry(self, placeholder_text="E-mail", width=300)
        self.email_entry.pack(pady=10)
        
        self.senha_entry = ctk.CTkEntry(self, placeholder_text="Senha", show="*", width=300)
        self.senha_entry.pack(pady=10)
        
        ctk.CTkButton(self, text="Login", width=300, command=self.fazer_login).pack(pady=20)
        
        self.link_cadastro = ctk.CTkLabel(self, text="Não tem conta? Cadastre-se aqui", 
                                          text_color="gray", cursor="hand2")
        self.link_cadastro.pack()
        self.link_cadastro.bind("<Button-1>", lambda e: self.abrir_cadastro())


    # Validação de Login
    def fazer_login(self):
        email = self.email_entry.get()
        senha = self.senha_entry.get()

        if self.controller.login(email, senha):
            # 1. Fecha a janela de login
            self.destroy() 
            messagebox.showinfo("Sucesso", "Bem-vindo ao Dashboard!")

            # 2. Abre o Dashboard
            self.dashboard = DashboardView(self.controller)
            self.dashboard.mainloop()

        else:
            messagebox.showerror("Erro", "Usuário ou senha inválidos.")


    # Abri a tela de cadastro se o usuário não estiver cadastro
    def abrir_cadastro(self):
        if hasattr(self, "janela_cadastro") and self.janela_cadastro.winfo_exists():
           self.janela_cadastro.focus()
        else:
           self.janela_cadastro = UsuariosView(self.controller)


        
