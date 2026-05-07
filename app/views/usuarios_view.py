import customtkinter as ctk
from tkinter import messagebox, ttk

# Cadastro de Usuários
class UsuariosView(ctk.CTkToplevel):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.title("Gerenciamento de Usuários")
        self.geometry("1024x600")
        
        # --- Título ---
        ctk.CTkLabel(self, text="Cadastro de Usuários", font=("Roboto", 20, "bold")).pack(pady=15)

        # --- Container de Formulário ---
        self.frame_form = ctk.CTkFrame(self)
        self.frame_form.pack(pady=10, padx=20, fill="x")

        self.id_entry = ctk.CTkEntry(self.frame_form, placeholder_text="ID", state="disabled", width=60)
        self.id_entry.grid(row=0, column=0, padx=10, pady=10)

        self.nome_entry = ctk.CTkEntry(self.frame_form, placeholder_text="Nome Completo", width=250)
        self.nome_entry.grid(row=0, column=1, padx=10, pady=10)

        self.user_entry = ctk.CTkEntry(self.frame_form, placeholder_text="Usuário")
        self.user_entry.grid(row=1, column=0, padx=10, pady=10)

        self.email_entry = ctk.CTkEntry(self.frame_form, placeholder_text="E-mail", width=250)
        self.email_entry.grid(row=1, column=1, padx=10, pady=10)

        self.senha_entry = ctk.CTkEntry(self.frame_form, placeholder_text="Senha (nova para atualizar)", show="*")
        self.senha_entry.grid(row=2, column=0, padx=10, pady=10)

        # --- Container de Botões ---
        self.frame_botoes = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_botoes.pack(pady=20)

        ctk.CTkButton(self.frame_botoes, text="Cadastrar", fg_color="green", command=self.acao_inserir).grid(row=0, column=0, padx=5)
        ctk.CTkButton(self.frame_botoes, text="Atualizar", fg_color="orange", command=self.acao_atualizar).grid(row=0, column=1, padx=5)
        ctk.CTkButton(self.frame_botoes, text="Deletar", fg_color="red", command=self.acao_deletar).grid(row=0, column=2, padx=5)
        ctk.CTkButton(self.frame_botoes, text="Limpar", fg_color="gray", command=self.limpar_campos).grid(row=0, column=3, padx=5)

        # --- Tabela (Treeview) ---
        self.tree = ttk.Treeview(self, columns=("ID", "Nome", "Usuário", "E-mail", "Data"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nome", text="Nome")
        self.tree.heading("Usuário", text="Usuário")
        self.tree.heading("E-mail", text="E-mail")
        self.tree.heading("Data", text="Data/Hora")
        self.tree.pack(expand=True, fill="both", padx=20, pady=10)
        
        self.tree.bind("<<TreeviewSelect>>", self.carregar_campos_selecionados)

        # --- Inicialização ---
        self.carregar_dados_tabela()
        self.after(200, self.grab_set) # Evita o erro de "window not viewable"

    # Limpar os campos preenchidos
    def limpar_campos(self):
        self.id_entry.configure(state="normal")
        self.id_entry.delete(0, 'end')
        self.id_entry.configure(state="disabled")
        self.nome_entry.delete(0, 'end')
        self.user_entry.delete(0, 'end')
        self.email_entry.delete(0, 'end')
        self.senha_entry.delete(0, 'end')



    # Carrega a tabela com os dados dos usuários cadastrados
    def carregar_dados_tabela(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        usuarios = self.controller.listar_usuarios()
        for usuario in usuarios:
            self.tree.insert("", "end", values=usuario)
    


    # Carra o usuario selecionado
    def carregar_campos_selecionados(self, event):
        selecao = self.tree.selection()
        if not selecao: return
        
        valores = self.tree.item(selecao[0], "values")
        self.limpar_campos()
        
        self.id_entry.configure(state="normal")
        self.id_entry.insert(0, valores[0])
        self.id_entry.configure(state="disabled")
        self.nome_entry.insert(0, valores[1])
        self.user_entry.insert(0, valores[2])
        self.email_entry.insert(0, valores[3])



    # Cadastrar um usuario
    def acao_inserir(self):
        nome, user, email, senha = self.nome_entry.get(), self.user_entry.get(), self.email_entry.get(), self.senha_entry.get()
        if all([nome, user, email, senha]):
            if self.controller.salvar_usuario(nome, user, email, senha):
                messagebox.showinfo("Sucesso", "Usuário inserido!")
                self.limpar_campos()
                self.carregar_dados_tabela()
            else:
                messagebox.showerror("Erro", "Falha ao inserir.")
        else:
            messagebox.showwarning("Aviso", "Preencha todos os campos!")



    # Atualizar um usuario
    def acao_atualizar(self):
        id_user = self.id_entry.get()
        if not id_user:
            messagebox.showwarning("Aviso", "Selecione um usuário!")
            return
        
        senha = self.senha_entry.get()
        sucesso = self.controller.atualizar_usuario(
            id_user, self.nome_entry.get(), self.user_entry.get(), 
            self.email_entry.get(), senha if senha else None
        )
        if sucesso:
            messagebox.showinfo("Sucesso", "Usuário atualizado!")
            self.limpar_campos()
            self.carregar_dados_tabela()
    

    # Deletar um usuário
    def acao_deletar(self):
        id_user = self.id_entry.get()
        if id_user and messagebox.askyesno("Confirmar", f"Excluir ID {id_user}?"):
            if self.controller.deletar_usuario(id_user):
                self.limpar_campos()
                self.carregar_dados_tabela()
