import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk(fg_color='#132336')
janela.geometry("900x800")
janela.title("Sistema de cadastro de Veículos")
janela.iconbitmap("icone_moto.ico")

frame_lateral = ctk.CTkFrame(
    janela,
    width=500,
    fg_color="#0D1826",
    corner_radius=0
)
frame_lateral.pack(side="left", fill="y")
frame_lateral.pack_propagate(False)

frame_conteudo = ctk.CTkFrame(janela, fg_color="transparent")
frame_conteudo.pack(side="left", fill="both", expand=True, padx=20, pady=20)

veículos_cadastrados = []

def cadastrar_veiculo():
    janela_cadastro = ctk.CTkToplevel(janela, fg_color='#132336')
    janela_cadastro.geometry("700x500")

    janela_cadastro.iconbitmap("icone_moto.ico")
    janela_cadastro.title("Cadastro de Veículo")

    janela_cadastro.grab_set()

    texto = ctk.CTkLabel(
        master=janela_cadastro,
        text="Preencha as informações",
        font=("Arial", 30, "bold"),
        text_color="#A6CEFF"    
    )
    texto.pack(pady=(10))

    nome_a = ctk.CTkLabel(
        master=janela_cadastro,
        text="Nome do veículo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
    )
    nome_a.pack(pady=(5,5))

    nome = ctk.CTkEntry(
        master=janela_cadastro,
        placeholder_text="Digite aqui:",
        width=200,
    )
    nome.pack(pady=(0,10))

    empresa_a = ctk.CTkLabel(
        master=janela_cadastro,
        text="Empresa dona do modelo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
    )
    empresa_a.pack(pady=(5,5))

    empresa = ctk.CTkEntry(
            master=janela_cadastro,
            placeholder_text="Digite aqui:",
            width=200,
        )
    empresa.pack(pady=(0,10))
    
    cilindradas_a = ctk.CTkLabel(
        master=janela_cadastro,
        text="Cilindradas do veículo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
    )
    cilindradas_a.pack(pady=(5,5))

    cilindradas = ctk.CTkEntry(
        master=janela_cadastro,
        placeholder_text="Digite aqui:",
        width=200,
    )
    cilindradas.pack(pady=(0,10))
    
    cor_a = ctk.CTkLabel(
        master=janela_cadastro,
        text="Cor do veículo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
        )
    cor_a.pack(pady=(5,5))

    
    cor = ctk.CTkEntry(
        master=janela_cadastro,
        placeholder_text="Digite aqui:",
        width=200,
    )
    cor.pack(pady=(0,10))
    
    ano_a = ctk.CTkLabel(
        master=janela_cadastro,
        text="Ano do veículo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
        )
    ano_a.pack(pady=(5,5))
    
    ano = ctk.CTkEntry(
        master=janela_cadastro,
        placeholder_text="Digite aqui:",
        width=200,
    )
    ano.pack(pady=(0,10))

    comandos_botoes = ctk.CTkFrame(
        master=janela_cadastro,
        fg_color="transparent"
    )
    comandos_botoes.pack(pady=(20,0))

    confirmar = ctk.CTkButton(
        master=comandos_botoes,
        text="Confirmar",
        fg_color="#ACBCCF",
        hover_color="#A1C6E3",
        font=("Arial", 17, 'bold'),
        text_color="#32587B",
        command=lambda: salvar(nome, empresa, cilindradas, cor, ano, janela_cadastro)
    )
    confirmar.pack(side='left', padx=10)

    voltar = ctk.CTkButton(
        master=comandos_botoes,
        text="Voltar",
        fg_color="#ACBCCF",
        hover_color="#A1C6E3",
        command=janela_cadastro.destroy,
        font=("Arial", 17, 'bold'),
        text_color="#32587B"
    )
    voltar.pack(side='left', padx=10)

    comandos_botoes = ctk.CTkFrame(
            master=janela_cadastro,
            fg_color="transparent"
        )
    comandos_botoes.pack(pady=(20,0))

def erro_salvar():
    messagebox.showerror("Erro!" , "Preencha todas as informações!")

def salvar(nome, empresa, cilindradas, cor, ano, janela):
    nome_v = nome.get()
    empresa_v = empresa.get()
    cilindradas_v = cilindradas.get()
    cor_v = cor.get()
    ano_v = ano.get()

    if nome_v == '' or empresa_v == '' or cilindradas_v == '' or cor_v == '' or ano_v == '':
        erro_salvar()

    else:
        veículos_cadastrados.append({
                "Nome" : nome_v,
                "Empresa" : empresa_v,
                "Cilindradas" : cilindradas_v,
                "Cor" : cor_v,
                "Ano" : ano_v
            })
        print(veículos_cadastrados)
        janela.destroy()

def listar():
    print('Você escolheu a opção listar veículos')

def pesquisar():
    print('Você escolheu a opção pesquisar veículos')

def excluir():
    print('Você escolheu a opçã excluir')

def alterar():
    print('Você escolheu a opção alterar veículo')

def relatorio():
    print('Você escolheu a opção relatório de veículos')

sugestao = ctk.CTkLabel(
    frame_lateral,
    text="Escolha uma Opção",
    font=("Arial", 33, "bold"),
    text_color="#A6CEFF"
)
sugestao.pack(pady=(250,30))

titulo = ctk.CTkLabel(
    frame_conteudo,
    text="Sistema de Cadastro de Veículos",
    font=("Arial", 30, "bold"),
    text_color="#A6CEFF"
)
titulo.pack(pady=(25,12))

fonte1 = ctk.CTkFont(
    family="Arial",
    size=28,
    weight='bold',
    underline=False,
    overstrike=False
)

fontbotao = ctk.CTkFont(
    family="Arial",
    size=28,
    weight='bold',
    underline=False,
    overstrike=False,
)

cadastrar = ctk.CTkButton(
    frame_lateral,
    text="Cadastrar Veículos",
    command=cadastrar_veiculo,
    width=450,
    height=67,
    corner_radius=20,
    font=fontbotao,
    fg_color="#ACBCCF",
    hover_color="#A1C6E3",
    text_color="#32587B"
)
cadastrar.pack(pady=(15,0))


listar = ctk.CTkButton(
    frame_lateral,
    text="Listar Veículos cadastrados",
    command=listar,
    width=450,
    height=67,
    corner_radius=20,
    font=fontbotao,
    fg_color="#ACBCCF",
    hover_color="#A1C6E3",
    text_color="#32587B"
)
listar.pack(pady=(15,0))

pesquisar = ctk.CTkButton(
    frame_lateral,
    text="Pesquisar Veículo",
    command=pesquisar,
    width=450,
    height=67,
    corner_radius=20,
    font=fontbotao,
    fg_color="#ACBCCF",
    hover_color="#A1C6E3",
    text_color="#32587B"
)
pesquisar.pack(pady=(15,0))

excluir = ctk.CTkButton(
    frame_lateral,
    text="Excluir Veículo",
    command=excluir,
    width=450,
    height=67,
    corner_radius=20,
    font=fontbotao,
    fg_color="#ACBCCF",
    hover_color="#A1C6E3",
    text_color="#32587B"
)
excluir.pack(pady=(15,0))

alterar = ctk.CTkButton(
    frame_lateral,
    text="Alterar Veículo",
    command=alterar,
    width=450,
    height=67,
    corner_radius=20,
    font=fontbotao,
    fg_color="#ACBCCF",
    hover_color="#A1C6E3",
    text_color="#32587B"
)
alterar.pack(pady=(15,0))

relatorio = ctk.CTkButton(
    frame_lateral,
    text="Relatório de Cadastros",
    command=relatorio,
    width=450,
    height=67,
    corner_radius=20,
    font=fontbotao,
    fg_color="#ACBCCF",
    hover_color="#A1C6E3",
    text_color="#32587B"
)
relatorio.pack(pady=(15,0))

janela.mainloop()