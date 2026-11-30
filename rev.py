
import customtkinter as ctk

janela = ctk.CTk()
janela.geometry("400x300")
janela.title("Menu Principal")

def abrir_tela_adicionar():
    tela_add = ctk.CTkToplevel(janela)
    tela_add.geometry("350x280")
    tela_add.title("Adicionar Veículo")
    tela_add.grab_set()
    
    titulo = ctk.CTkLabel(tela_add, text="Cadastrar Veículo", font=("Arial", 18, "bold"))
    titulo.pack(pady=15)
    
    campo_modelo = ctk.CTkEntry(tela_add, placeholder_text="Modelo do veículo", width=220)
    campo_modelo.pack(pady=10)
    
    # Botão principal (Salvar)
    btn_salvar = ctk.CTkButton(tela_add, text="Salvar", fg_color="#2e7d32", hover_color="#1b5e20")
    btn_salvar.pack(pady=(15, 5))
    
    # Botão Voltar (fecha apenas a 'tela_add' sem precisar criar outra função)
    btn_voltar = ctk.CTkButton(
        master=tela_add,
        text="Voltar",
        fg_color="#555555",       # Cor mais neutra para diferenciar do botão Salvar
        hover_color="#333333",
        command=tela_add.destroy  # <-- Fecha a janela secundária direto!
    )
    btn_voltar.pack(pady=5)

btn_abrir = ctk.CTkButton(janela, text="Abrir Cadastro", command=abrir_tela_adicionar)
btn_abrir.pack(pady=100)

janela.mainloop()

