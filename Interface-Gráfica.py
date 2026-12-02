import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk(fg_color='#132336')
janela.title("Sistema de cadastro de Veículos")
janela.iconbitmap("icone_moto.ico")
janela.after(0, lambda: janela.state("zoomed"))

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

titulo = ctk.CTkLabel(
    frame_conteudo,
    text="Sistema de Cadastro de Veículos",
    font=("Arial", 30, "bold"),
    text_color="#A6CEFF"
)
titulo.pack(pady=(25,12))

frame_dinamico = ctk.CTkFrame(frame_conteudo, fg_color="transparent")
frame_dinamico.pack(fill="both", expand=True)

veículos_cadastrados = []

fonte_r = ctk.CTkFont(
    family="Arial",
    size=27,
    weight='bold',
    underline=False,
    overstrike=False
)

def limpar_tela():
    for i in frame_dinamico.winfo_children():
        i.destroy()

def cadastrar_veiculo():
    limpar_tela()

    texto = ctk.CTkLabel(
        master=frame_dinamico,
        text="Preencha as informações:",
        font=("Arial", 30, "bold"),
        text_color="#A6CEFF"    
    )
    texto.pack(pady=(100, 7))

    nome_a = ctk.CTkLabel(
        master=frame_dinamico,
        text="Nome do veículo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
    )
    nome_a.pack(pady=(5,5))

    nome = ctk.CTkEntry(
        master=frame_dinamico,
        placeholder_text="Digite aqui:",
        width=200,
    )
    nome.pack(pady=(0,10))

    empresa_a = ctk.CTkLabel(
        master=frame_dinamico,
        text="Empresa dona do modelo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
    )
    empresa_a.pack(pady=(5,5))

    empresa = ctk.CTkEntry(
            master=frame_dinamico,
            placeholder_text="Digite aqui:",
            width=200,
        )
    empresa.pack(pady=(0,10))
    
    cilindradas_a = ctk.CTkLabel(
        master=frame_dinamico,
        text="Cilindradas do veículo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
    )
    cilindradas_a.pack(pady=(5,5))

    cilindradas = ctk.CTkEntry(
        master=frame_dinamico,
        placeholder_text="Digite aqui:",
        width=200,
    )
    cilindradas.pack(pady=(0,10))
    
    cor_a = ctk.CTkLabel(
        master=frame_dinamico,
        text="Cor do veículo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
        )
    cor_a.pack(pady=(5,5))

    
    cor = ctk.CTkEntry(
        master=frame_dinamico,
        placeholder_text="Digite aqui:",
        width=200,
    )
    cor.pack(pady=(0,10))
    
    ano_a = ctk.CTkLabel(
        master=frame_dinamico,
        text="Ano do veículo",
        font=("Arial", 20, "bold"),
        text_color="#A6CEFF"
        )
    ano_a.pack(pady=(5,5))
    
    ano = ctk.CTkEntry(
        master=frame_dinamico,
        placeholder_text="Digite aqui:",
        width=200,
    )
    ano.pack(pady=(0,10))

    comandos_botoes = ctk.CTkFrame(
        master=frame_dinamico,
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
        command=lambda: salvar(nome, empresa, cilindradas, cor, ano)
    )
    confirmar.pack(side='left', padx=10)

    voltar = ctk.CTkButton(
        master=comandos_botoes,
        text="Voltar",
        fg_color="#ACBCCF",
        hover_color="#A1C6E3",
        command=limpar_tela,
        font=("Arial", 17, 'bold'),
        text_color="#32587B"
    )
    voltar.pack(side='left', padx=10)

    comandos_botoes = ctk.CTkFrame(
            master=frame_dinamico,
            fg_color="transparent"
        )
    comandos_botoes.pack(pady=(20,0))

def erro_salvar():
    messagebox.showerror("Erro!" , "Preencha todas as informações!")

def salvar(nome, empresa, cilindradas, cor, ano):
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
        limpar_tela()

def listar():
    print('Você escolheu a opção listar veículos')

def pesquisar():
    print('Você escolheu a opção pesquisar veículos')

def excluir():
    print('Você escolheu a opçã excluir')

def alterar():
    print('Você escolheu a opção alterar veículo')

def relatorio():
    limpar_tela()

    quadrado = ctk.CTkFrame(
        master=frame_dinamico,
        fg_color="#233C5E",
        border_color="#ffffff",
        border_width=2,
        corner_radius=20,
        width=300
    )
    quadrado.pack(pady=40, padx=60, fill="both", expand=True)

    total_v = len(veículos_cadastrados)

    if total_v == 0:
        msg_erro = ctk.CTkLabel(
        master=quadrado,
        text="AINDA NÃO EXISTEM VEÍCULOS CADASTRADOS",
        font=("Arial", 30, "bold"),
        text_color="#FF0000"  
        )
        msg_erro.pack(pady=(300))

    else:
        titulo_r = ctk.CTkLabel(
        master=quadrado,
        text="Relatório de Veículos Cadastrados:",
        font=("Arial", 30, "bold"),
        text_color="#A6CEFF"
    )
        titulo_r.pack(pady=(30,30))

        veiculos_c = ctk.CTkLabel(
        master=quadrado,
        text_color="#A6CEFF",
        text=(f"TOTAL DE VEÍCULOS CADASTRADOS - {total_v}"),
        font=fonte_r
    )
        veiculos_c.pack(pady=(0,0))

    acima = ctk.CTkLabel(
        master=quadrado,
        text="Veículos cadastrados com mais de 150 cilindradas:",
        font=("Arial", 30, "bold"),
        text_color="#A6CEFF"
    )
    acima.pack(pady=(20,8))

    for i in veículos_cadastrados:
        if int(i["Cilindradas"]) >= 150:
            mostrar = (f"Nome: {i['Nome']} - Empresa: {i['Empresa']} - Cilindradas: {i['Cilindradas']} - Cor: {i['Cor']} - Ano: {i['Ano']}"
            )

            exibindo = ctk.CTkLabel(
                master=quadrado,
                text=mostrar,
                font=("Arial", 16, "bold"),
                text_color="#A6CEFF"
            )
            exibindo.pack(pady=(0,0))

sugestao = ctk.CTkLabel(
    frame_lateral,
    text="Escolha uma Opção:",
    font=("Arial", 33, "bold"),
    text_color="#A6CEFF"
)
sugestao.pack(pady=(250,30))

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