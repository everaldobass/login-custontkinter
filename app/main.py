import customtkinter as ctk
from models.database import init_db
from controllers.auth_controller import AuthController
from views.login_view import LoginView

if __name__ == "__main__":
    init_db() # Garante que o banco e admin existam
    ctk.set_appearance_mode("dark")
    
    app_controller = AuthController()
    app = LoginView(app_controller)
    app.mainloop()
