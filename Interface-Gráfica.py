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
    font=("Arial", 35, "bold"),
    text_color="#A6CEFF"
)
titulo.pack(pady=(25,8))

frame_dinamico = ctk.CTkFrame(frame_conteudo, fg_color="transparent")
frame_dinamico.pack(fill="both", expand=True)

veiculos_cadastrados = []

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

def erro_salvar():
    messagebox.showerror("Erro!" , "Preencha todas as informações!")

def salvar(nome, empresa, cilindradas, cor, ano):
    nome_v = nome.get().strip()
    empresa_v = empresa.get().strip()
    cilindradas_v = cilindradas.get().strip()
    cor_v = cor.get().strip()
    ano_v = ano.get().strip()

    if nome_v == '' or empresa_v == '' or cilindradas_v == '' or cor_v == '' or ano_v == '':
        erro_salvar()
        return

    if not cilindradas_v.isdigit() or not ano_v.isdigit():
        messagebox.showerror("Erro!", "Cilindradas e Ano devem conter apenas números!")
        return

    veiculos_cadastrados.append({
        "Nome": nome_v,
        "Empresa": empresa_v,
        "Cilindradas": cilindradas_v,
        "Cor": cor_v,
        "Ano": ano_v
    })
    messagebox.showinfo("Sucesso!", "Veículo cadastrado com sucesso!")
    limpar_tela()

def listar():

    limpar_tela()
    print('Você escolheu a opção listar veículos')

    total_v = len(veiculos_cadastrados)
    
    if total_v == 0:
        quadrado = ctk.CTkFrame(
            master=frame_dinamico,
            fg_color="#233C5E",
            border_color="#ffffff",
            border_width=2,
            corner_radius=20,
            width=300
        )
                
        quadrado.pack(pady=40, padx=60, fill="both", expand=True)

        msg_erro = ctk.CTkLabel(
        master=quadrado,
        text="AINDA NÃO EXISTEM VEÍCULOS CADASTRADOS",
        font=("Arial", 35, "bold"),
        text_color="#FF0000"  
        )
        msg_erro.pack(pady=(300))

    else:
        listar_motos = ""
        numerador = 1
        for moto in veiculos_cadastrados:
            listar_motos += f"{numerador} - {moto['Nome']} - {moto['Empresa']} - {moto['Cilindradas']}cc - {moto['Cor']} - {moto['Ano']}\n"
            numerador+=1

        quadrado = ctk.CTkFrame(
                master=frame_dinamico,
                fg_color="#233C5E",
                border_color="#ffffff",
                border_width=2,
                corner_radius=20,
                width=300
            )
        
        quadrado.pack(pady=40, padx=60, fill="both", expand=True)

        texto_de_lista = ctk.CTkLabel(
                master=quadrado,
                text="Aqui está a lista de veículos cadastrados:",
                font=("Arial", 30, "bold"),
                text_color="#A6CEFF"
        )

        texto_de_lista.pack(pady=(100, 7))
        
        motos_cadastradas = ctk.CTkLabel(
            master=quadrado,
            text=listar_motos,
            font=("Arial", 25, "bold"),
            text_color="#A6CEFF"
        )
        
        motos_cadastradas.pack(pady=(10, 7))

def pesquisar():
    limpar_tela()
    total_v = len(veiculos_cadastrados)

    quadrado = ctk.CTkFrame(
        master=frame_dinamico,
        fg_color="#233C5E",
        border_color="#ffffff",
        border_width=2,
        corner_radius=20,
        width=300
    )    
    quadrado.pack(pady=40, padx=60, fill="both", expand=True)
    
    if total_v == 0:
        msg_erro = ctk.CTkLabel(
            master=quadrado,
            text="AINDA NÃO EXISTEM VEÍCULOS CADASTRADOS",
            font=("Arial", 35, "bold"),
            text_color="#FF0000"  
        )
        msg_erro.pack(pady=(300))

    else:    
        texto_de_lista = ctk.CTkLabel(
            master=quadrado,
            text="Qual característica você deseja pesquisar?",
            font=("Arial", 30, "bold"),
            text_color="#A6CEFF"
        )
        texto_de_lista.pack(pady=(60, 15))

        caracteristica = ctk.CTkEntry(
            master=quadrado,
            placeholder_text="Digite aqui:",
            width=250,
        )
        caracteristica.pack(pady=(0, 15))

        resultado = None

        def pesquisar_caracteristica():
            nonlocal resultado
            termo = caracteristica.get().strip().lower()

            if termo == "":
                messagebox.showerror("Erro!", "Digite algo para pesquisar!")
                return

            resultado_pesquisa = ""
            for i in veiculos_cadastrados:
                if any(termo in str(valor).lower() for valor in i.values()):
                    resultado_pesquisa += f"{i['Nome']} - {i['Empresa']} - {i['Cilindradas']}cc - {i['Cor']} - {i['Ano']}\n"

            if resultado_pesquisa == "":
                resultado_pesquisa = "Nenhum veículo encontrado com essa característica."

            if resultado is not None:
                resultado.destroy()

            resultado = ctk.CTkLabel(
                master=quadrado,
                text=resultado_pesquisa,
                font=("Arial", 22, "bold"),
                text_color="#A6CEFF"
            )
            resultado.pack(pady=(20, 7))

        botao_pesquisar = ctk.CTkButton(
            master=quadrado,
            text="Pesquisar",
            fg_color="#ACBCCF",
            hover_color="#A1C6E3",
            font=("Arial", 20, "bold"),
            text_color="#32587B",
            command=pesquisar_caracteristica
        )
        botao_pesquisar.pack(pady=(10, 20))

def excluir_veiculo():
    limpar_tela()
    total_v = len(veiculos_cadastrados)

    quadrado = ctk.CTkFrame(
        master=frame_dinamico,
        fg_color="#233C5E",
        border_color="#ffffff",
        border_width=2,
        corner_radius=20,
        width=300
    )
    quadrado.pack(pady=40, padx=60, fill="both", expand=True)
    
    if total_v == 0:
        msg_erro = ctk.CTkLabel(
            master=quadrado,
            text="AINDA NÃO EXISTEM VEÍCULOS CADASTRADOS",
            font=("Arial", 35, "bold"),
            text_color="#FF0000"  
        )
        msg_erro.pack(pady=(300))

    else:
        texto_excluir = ctk.CTkLabel(
            master=quadrado,
            text="Qual das opções você deseja excluir?",
            font=("Arial", 30, "bold"),
            text_color="#A6CEFF"
        )
        texto_excluir.pack(pady=(40, 15))

        listar_motos = ""
        numerador = 1
        for moto in veiculos_cadastrados:
            listar_motos += f"{numerador} - {moto['Nome']} - {moto['Empresa']} - {moto['Cilindradas']}cc - {moto['Cor']} - {moto['Ano']}\n"
            numerador += 1
        
        moto_excluida = ctk.CTkLabel(
            master=quadrado,
            text=listar_motos,
            font=("Arial", 20, "bold"),
            text_color="#A6CEFF"
        )
        moto_excluida.pack(pady=(10, 15))

        moto_escolhida = ctk.CTkEntry(
            master=quadrado,
            placeholder_text="Digite o número aqui:",
            width=250,
        )
        moto_escolhida.pack(pady=(0, 15))

        def confirmar_exclusao():
            valor = moto_escolhida.get().strip()

            if not valor.isdigit():
                messagebox.showerror("Erro!", "Digite apenas o número do veículo!")
                return

            escolha = int(valor)
            if 1 <= escolha <= len(veiculos_cadastrados):
                moto = veiculos_cadastrados.pop(escolha - 1)
                messagebox.showinfo("Removido!", f"O veículo {moto['Nome']} foi removido com sucesso!")
            else:
                messagebox.showerror("Erro!", "Número de veículo inválido!")
                return

            if len(veiculos_cadastrados) == 0:
                excluir_veiculo()
                return

            nova_lista = ""
            numerador = 1
            for moto in veiculos_cadastrados:
                nova_lista += f"{numerador} - {moto['Nome']} - {moto['Empresa']} - {moto['Cilindradas']}cc - {moto['Cor']} - {moto['Ano']}\n"
                numerador += 1

            moto_excluida.configure(text=nova_lista)
            moto_escolhida.delete(0, "end")

        exclusao = ctk.CTkButton(
            master=quadrado,
            text="Excluir",
            fg_color="#ACBCCF",
            hover_color="#A1C6E3",
            font=("Arial", 20, "bold"),
            text_color="#32587B",
            command=confirmar_exclusao
        )
        exclusao.pack(pady=(10, 20))

def alterar():
    limpar_tela()
    
    quadrado_al = ctk.CTkFrame(
        master=frame_dinamico,
        fg_color="#233C5E",
        border_color="#ffffff",
        border_width=2,
        corner_radius=20,
        width=300
            )
    quadrado_al.pack(pady=40, padx=60, fill="both", expand=True)

    if len(veiculos_cadastrados) != 0:
    
        titulo_alterar = ctk.CTkLabel(
            master=quadrado_al,
            text="Digite o número do veículo que você deseja alterar",
            font=("Arial", 30, "bold"),
            text_color="#A6CEFF"
            )
        titulo_alterar.pack(pady=(10,28))

        cont=1
        for i in veiculos_cadastrados:
            op = (f"{cont} - {i['Nome']} {i['Empresa']} {i['Cilindradas']} {i['Cor']} {i['Ano']}")
            cont+=1

            opcoes = ctk.CTkLabel(
                master=quadrado_al,
                text=op,
                font=("Arial", 19, "bold"),
                text_color="#A6CEFF"
                )
            opcoes.pack(pady=(0,20))

        resp = ctk.CTkEntry(
            master=quadrado_al,
            placeholder_text="Digite aqui...",
            width=300
        )
        resp.pack(pady=(17,0))

        comandos_botoes = ctk.CTkFrame(
            master=quadrado_al,
            fg_color="transparent"
                )
        comandos_botoes.pack(pady=(20,0))

        def limpar_quadrado():
            for i in quadrado_al.winfo_children():
                i.destroy()

        def escolha_alterar(veiculo):
            limpar_quadrado()

            alterando = ctk.CTkLabel(
                master=quadrado_al,
                text=f"Veículo escolhido para alterar: {veiculo['Nome']} - {veiculo['Empresa']} - {veiculo['Cilindradas']} - {veiculo['Ano']} - {veiculo['Cor']}",
                font=("Arial", 19, "bold"),
                text_color="#A6CEFF"
            )
            alterando.pack(pady=(20,10))

            titulo_escolha = ctk.CTkLabel(
                master=quadrado_al,
                text="Digite o número da categoria que você deseja alterar:",
                font=("Arial", 30, "bold"),
                text_color="#A6CEFF"
                )
            titulo_escolha.pack(pady=(10,28))

            opcoes = ctk.CTkLabel(
                master=quadrado_al,
                text="1 - Nome\n2 - Empresa\n 3 - Cilindradas\n4 - Cor\n5 - Ano",
                font=("Arial", 19, "bold"),
                text_color="#A6CEFF"
                )
            opcoes.pack(pady=(0,20))

            escolha = ctk.CTkEntry(
                master=quadrado_al,
                placeholder_text="Número da categoria (1 a 5)...",
                width=300
                )
            escolha.pack(pady=(5, 10))
        
            novo_valor = ctk.CTkEntry(
                master=quadrado_al,
                placeholder_text="Digite o novo valor...",
                width=300
                )
            novo_valor.pack(pady=(5, 15))

            def salvar_alteracao():
                escolha_usu = escolha.get().strip()
                nova_alteracao = novo_valor.get().strip()

                categorias = {
                    1: "Nome",
                    2: "Empresa",
                    3: "Cilindradas",
                    4: "Cor",
                    5: "Ano"
                }

                if not escolha_usu.isdigit() or int(escolha_usu) not in categorias:
                    messagebox.showerror("Erro!", "Escolha uma opção válida de 1 a 5!")
                    return

                if nova_alteracao == "":
                    messagebox.showerror("Erro!", "Não prossiga sem digitar um novo valor!")
                    return

                chave = categorias[int(escolha_usu)]

                if chave in ["Cilindradas", "Ano"] and not nova_alteracao.isdigit():
                    messagebox.showerror("Erro!", f"O campo {chave} aceita apenas números!")
                    return

                veiculo[chave] = nova_alteracao

                limpar_quadrado()
                
                msg_sucesso = ctk.CTkLabel(
                    master=quadrado_al,
                    text="Veículo alterado com sucesso",
                    font=("Arial", 28, "bold"),
                    text_color="#7CFC00"
                    )
                msg_sucesso.pack(pady=(200))

            btn_salvar = ctk.CTkButton(
                master=quadrado_al,            
                text="Salvar Alteração",
                fg_color="#ACBCCF",
                hover_color="#A1C6E3",
                font=("Arial", 17, "bold"),
                text_color="#32587B",
                command=salvar_alteracao
                )
            btn_salvar.pack(pady=10)

        def resp_usu():
            respota_usu = resp.get().strip()

            if not respota_usu.isdigit():
                messagebox.showerror("Erro!", "Responda apenas com números")
                return

            num = int(respota_usu)
            
            if num < 1 or num >len(veiculos_cadastrados):
                messagebox.showerror("Erro!", "Responda apenas com os números disponíveis")
                return

            veiculo_esocolhido = veiculos_cadastrados[num-1]
            print(veiculo_esocolhido)
            escolha_alterar(veiculo_esocolhido)
            

        confirm = ctk.CTkButton(
            master=comandos_botoes,
            text="Confirmar",
            fg_color="#ACBCCF",
            hover_color="#A1C6E3",
            font=("Arial", 17, 'bold'),
            text_color="#32587B",
            command=resp_usu
        )
        confirm.pack(pady=(15,0))
        

    else:
        aviso = ctk.CTkLabel(
            master=quadrado_al,
            text="AINDA NÃO EXISTEM VEÍCULOS CADASTRADOS",
            font=("Arial", 35, "bold"),
            text_color="#FF0000"
            )
        aviso.pack(pady=(300))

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

    total_v = len(veiculos_cadastrados)

    if total_v == 0:
        msg_erro = ctk.CTkLabel(
        master=quadrado,
        text="AINDA NÃO EXISTEM VEÍCULOS CADASTRADOS",
        font=("Arial", 35, "bold"),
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
        acima.pack(pady=(40,8))

        for i in veiculos_cadastrados:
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

        ano = ctk.CTkLabel(
        master=quadrado,
        text="Veículos com ano superior a 2010",
        font=("Arial", 30, "bold"),
        text_color="#A6CEFF"
        )
        ano.pack(pady=(40,8))

        for i in veiculos_cadastrados:
            if int(i["Ano"]) >= 2010:
                mostrar_a = (f"Nome: {i['Nome']}- Empresa: {i['Empresa']} - Cilindradas: {i['Cilindradas']} - Cor: {i['Cor']} - Ano: {i['Ano']}")

                exibindo_a = ctk.CTkLabel(
                    master=quadrado,
                    text=mostrar_a,
                    font=("Arial", 16, "bold"),
                    text_color="#A6CEFF"
                )
                exibindo_a.pack(pady=(0,0))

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
    command=excluir_veiculo,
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