
import os
import subprocess
import threading
import json
import webbrowser

from datetime import datetime
from pathlib import Path
from tkinter import messagebox

import customtkinter as ctk
from PIL import Image

from n8n_integracao import n8n


# ==========================================
# CAMINHOS E CORES DO BLOOM
# ==========================================

PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_ASSETS = PASTA_PROJETO / "assets"

ROSA_CLARO = "#FCE4EF"
ROSA = "#EFA3C7"
PINK = "#E83E91"
PINK_HOVER = "#CB2878"
BRANCO = "#FFFFFF"
GRAFITE = "#29212B"
CINZA = "#777078"
ROSA_CARD = "#FBEAF2"

URL_GOOGLE_AGENDA = "https://calendar.google.com/calendar/u/0/r"


# ==========================================
# CONFIGURAÇÕES DA JANELA
# ==========================================

ctk.set_appearance_mode("light")

janela = ctk.CTk()
janela.title("BLOOM | Personal Automation Studio")
janela.geometry("1350x900")
janela.minsize(1180, 780)
janela.configure(fg_color=ROSA_CLARO)


# ==========================================
# CARREGAMENTO DAS IMAGENS
# ==========================================

imagens_bloom = {}


def carregar_imagem(nome_arquivo, tamanho):

    caminho = PASTA_ASSETS / nome_arquivo

    if not caminho.exists():
        return None

    imagem_original = Image.open(caminho).convert("RGBA")

    imagem_ctk = ctk.CTkImage(
        light_image=imagem_original,
        dark_image=imagem_original,
        size=tamanho
    )

    imagens_bloom[nome_arquivo] = imagem_ctk

    return imagem_ctk


logo_bloom = carregar_imagem("logo_bloom.png", (112, 100))
imagem_faculdade = carregar_imagem("faculdade.png", (155, 155))
imagem_estudo = carregar_imagem("estudo_pessoal.png", (155, 155))
imagem_rotina = carregar_imagem("comecar_dia.png", (155, 155))
imagem_desenvolvimento = carregar_imagem("desenvolvimento.png", (155, 155))


# ==========================================
# SITES DOS AMBIENTES
# ==========================================

SITES_FACULDADE = [
    "https://unip.br/aluno/central/",
    "https://teams.cloud.microsoft/",
    "https://notebook.google.com/",
    "https://chatgpt.com/",
    "https://claude.ai/new",
]

SITES_ESTUDO_PESSOAL = [
    "https://chatgpt.com/",
    "https://claude.ai/new",
    "https://www.youtube.com/",
    "https://docs.google.com/document/u/0/",
]

SITES_COMECAR_DIA = [
    "https://mail.google.com/mail/u/0/?tab=rm&ogbl#inbox",
    "https://www.linkedin.com/feed/foryou/",
    "https://culto-equipe-flow.base44.app/",
    "https://web.whatsapp.com/",
]

SITES_DESENVOLVIMENTO = [
    "https://chatgpt.com/",
    "https://claude.ai/new",
    "http://localhost:5678/home/workflows",
]


# ==========================================
# CONFIGURAÇÕES SALVAS DO BLOOM
# ==========================================

CONFIG_PATH = PASTA_PROJETO / "bloom_config.json"

AMBIENTES = {
    "Faculdade": SITES_FACULDADE,
    "Estudo pessoal": SITES_ESTUDO_PESSOAL,
    "Começar o dia": SITES_COMECAR_DIA,
    "Desenvolvimento": SITES_DESENVOLVIMENTO
}


def carregar_configuracoes():

    if CONFIG_PATH.exists():

        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            for ambiente in AMBIENTES:

                if ambiente in dados and isinstance(dados[ambiente], list):
                    AMBIENTES[ambiente] = dados[ambiente]

        except (OSError, json.JSONDecodeError):

            messagebox.showwarning(
                "BLOOM",
                "Não foi possível carregar as configurações salvas."
            )


def salvar_configuracoes():

    with open(CONFIG_PATH, "w", encoding="utf-8") as arquivo:

        json.dump(
            AMBIENTES,
            arquivo,
            ensure_ascii=False,
            indent=4
        )


carregar_configuracoes()


# ==========================================
# AUTOMAÇÕES DOS AMBIENTES
# ==========================================

def abrir_sites(sites):

    if not sites:

        messagebox.showwarning(
            "BLOOM",
            "Nenhum link foi configurado para este ambiente."
        )

        return

    subprocess.Popen([
        "google-chrome",
        "--new-window",
        *sites
    ])


def abrir_faculdade():
    abrir_sites(AMBIENTES["Faculdade"])


def abrir_estudo_pessoal():
    abrir_sites(AMBIENTES["Estudo pessoal"])


def abrir_comecar_dia():
    abrir_sites(AMBIENTES["Começar o dia"])


def abrir_desenvolvimento():

    abrir_sites(AMBIENTES["Desenvolvimento"])

    subprocess.Popen([
        "code",
        str(PASTA_PROJETO)
    ])


# ==========================================
# ABRIR GOOGLE CALENDAR
# ==========================================

def abrir_google_agenda():

    try:

        webbrowser.open(URL_GOOGLE_AGENDA)

    except Exception as erro:

        messagebox.showerror(
            "BLOOM",
            f"Não foi possível abrir o Google Calendar.\n\n{erro}"
        )


def executar_ambiente(nome, comando):

    atualizar_menu(nome)
    comando()


# ==========================================
# MENU LATERAL
# ==========================================

menu = ctk.CTkFrame(
    janela,
    width=245,
    corner_radius=0,
    fg_color=ROSA_CLARO
)

menu.pack(side="left", fill="y")
menu.pack_propagate(False)


if logo_bloom:

    ctk.CTkLabel(
        menu,
        text="",
        image=logo_bloom
    ).pack(pady=(28, 0))

else:

    ctk.CTkLabel(
        menu,
        text="💻",
        font=("Arial", 58),
        text_color=GRAFITE
    ).pack(pady=(28, 0))


ctk.CTkLabel(
    menu,
    text="BLOOM",
    font=("Arial", 29, "bold"),
    text_color=GRAFITE
).pack(pady=(0, 4))


ctk.CTkFrame(
    menu,
    height=2,
    fg_color=ROSA
).pack(fill="x", padx=28, pady=(0, 25))


ctk.CTkLabel(
    menu,
    text="MEUS AMBIENTES",
    font=("Arial", 11, "bold"),
    text_color=GRAFITE
).pack(anchor="w", padx=25, pady=(0, 12))


# ==========================================
# CONTROLE DOS BOTÕES DO MENU
# ==========================================

botoes_menu = {}


def atualizar_menu(botao_ativo):

    for nome, botao in botoes_menu.items():

        if nome == botao_ativo:

            botao.configure(
                fg_color=PINK,
                text_color=BRANCO,
                font=("Arial", 14, "bold")
            )

        else:

            botao.configure(
                fg_color="transparent",
                text_color=GRAFITE,
                font=("Arial", 14, "normal")
            )


def criar_botao_menu(texto, comando, nome):

    botao = ctk.CTkButton(
        menu,
        text=texto,
        font=("Arial", 14),
        fg_color="transparent",
        hover_color=ROSA,
        text_color=GRAFITE,
        anchor="w",
        corner_radius=12,
        height=48,
        command=comando
    )

    botao.pack(
        fill="x",
        padx=18,
        pady=5
    )

    botoes_menu[nome] = botao

    return botao


# ==========================================
# ÁREA PRINCIPAL
# ==========================================

conteudo = ctk.CTkFrame(
    janela,
    fg_color=ROSA_CLARO,
    corner_radius=0
)

conteudo.pack(
    side="left",
    fill="both",
    expand=True
)


def limpar_conteudo():

    for widget in conteudo.winfo_children():
        widget.destroy()


# ==========================================
# FUNÇÃO PARA CRIAR OS CARTÕES
# ==========================================

def criar_cartao(
    parent,
    imagem,
    icone_fallback,
    titulo,
    descricao,
    comando,
    linha,
    coluna
):

    cartao = ctk.CTkFrame(
        parent,
        width=420,
        height=260,
        corner_radius=22,
        fg_color=ROSA_CARD,
        border_width=2,
        border_color=ROSA
    )

    cartao.grid(
        row=linha,
        column=coluna,
        padx=11,
        pady=11,
        sticky="nsew"
    )

    cartao.grid_propagate(False)

    area_imagem = ctk.CTkFrame(
        cartao,
        width=165,
        fg_color="transparent",
        corner_radius=0
    )

    area_imagem.pack(
        side="left",
        fill="y",
        padx=(15, 5),
        pady=15
    )

    area_imagem.pack_propagate(False)

    if imagem:

        ctk.CTkLabel(
            area_imagem,
            text="",
            image=imagem
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

    else:

        ctk.CTkLabel(
            area_imagem,
            text=icone_fallback,
            font=("Arial", 65),
            text_color=GRAFITE
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

    area_texto = ctk.CTkFrame(
        cartao,
        fg_color="transparent",
        corner_radius=0
    )

    area_texto.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(5, 18),
        pady=28
    )

    ctk.CTkLabel(
        area_texto,
        text=titulo,
        font=("Arial", 23, "bold"),
        text_color=GRAFITE,
        anchor="w",
        justify="left",
        wraplength=205
    ).pack(
        anchor="w",
        pady=(8, 8)
    )

    ctk.CTkLabel(
        area_texto,
        text=descricao,
        font=("Arial", 14),
        text_color=GRAFITE,
        anchor="w",
        justify="left",
        wraplength=205
    ).pack(
        anchor="w",
        pady=(0, 18)
    )

    ctk.CTkButton(
        area_texto,
        text="▶  Abrir ambiente",
        font=("Arial", 14, "bold"),
        fg_color=PINK,
        hover_color=PINK_HOVER,
        text_color=BRANCO,
        corner_radius=22,
        width=205,
        height=44,
        command=comando
    ).pack(
        anchor="w",
        side="bottom",
        pady=(8, 0)
    )


# ==========================================
# TELA INICIAL
# ==========================================

def mostrar_inicio():

    limpar_conteudo()
    atualizar_menu("🏠 Início")

    cabecalho = ctk.CTkFrame(
        conteudo,
        fg_color="transparent"
    )

    cabecalho.pack(
        fill="x",
        padx=42,
        pady=(38, 8)
    )

    ctk.CTkLabel(
        cabecalho,
        text="Bem-vinda, Danizinha!",
        font=("Arial", 34, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w")

    ctk.CTkLabel(
        cabecalho,
        text="O que vamos fazer hoje?",
        font=("Arial", 20),
        text_color=GRAFITE
    ).pack(
        anchor="w",
        pady=(5, 0)
    )

    area_cartoes = ctk.CTkFrame(
        conteudo,
        fg_color="transparent"
    )

    area_cartoes.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=(12, 30)
    )

    area_cartoes.grid_columnconfigure(0, weight=1)
    area_cartoes.grid_columnconfigure(1, weight=1)

    area_cartoes.grid_rowconfigure(0, weight=1)
    area_cartoes.grid_rowconfigure(1, weight=1)

    criar_cartao(
        area_cartoes,
        imagem_faculdade,
        "🎓",
        "Faculdade",
        "Abra seu ambiente de estudos da graduação.",
        abrir_faculdade,
        0,
        0
    )

    criar_cartao(
        area_cartoes,
        imagem_estudo,
        "📚",
        "Estudo pessoal",
        "Suas ferramentas de aprendizado e estudos independentes.",
        abrir_estudo_pessoal,
        0,
        1
    )

    criar_cartao(
        area_cartoes,
        imagem_rotina,
        "☀️",
        "Começar o dia",
        "Abra suas ferramentas para iniciar sua rotina.",
        abrir_comecar_dia,
        1,
        0
    )

    criar_cartao(
        area_cartoes,
        imagem_desenvolvimento,
        "💻",
        "Desenvolvimento",
        "Seu espaço de programação, projetos e automações.",
        abrir_desenvolvimento,
        1,
        1
    )


# ==========================================
# TELA DE CONFIGURAÇÕES
# ==========================================

def mostrar_configuracoes():

    limpar_conteudo()
    atualizar_menu("Configurações")

    cabecalho = ctk.CTkFrame(
        conteudo,
        fg_color="transparent"
    )

    cabecalho.pack(
        fill="x",
        padx=42,
        pady=(38, 8)
    )

    ctk.CTkLabel(
        cabecalho,
        text="Configurações",
        font=("Arial", 34, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w")

    ctk.CTkLabel(
        cabecalho,
        text="Personalize seus ambientes e ferramentas.",
        font=("Arial", 20),
        text_color=GRAFITE
    ).pack(
        anchor="w",
        pady=(5, 0)
    )

    cartao_config = ctk.CTkFrame(
        conteudo,
        fg_color=ROSA_CARD,
        corner_radius=22,
        border_width=2,
        border_color=ROSA
    )

    cartao_config.pack(
        fill="both",
        expand=True,
        padx=42,
        pady=(25, 35)
    )

    area_config = ctk.CTkFrame(
        cartao_config,
        fg_color="transparent"
    )

    area_config.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=30
    )

    ctk.CTkLabel(
        area_config,
        text="Gerenciar ambientes",
        font=("Arial", 23, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w")

    ctk.CTkLabel(
        area_config,
        text="Escolha um ambiente para visualizar e editar seus links.",
        font=("Arial", 14),
        text_color=CINZA
    ).pack(
        anchor="w",
        pady=(5, 25)
    )

    ctk.CTkLabel(
        area_config,
        text="Ambiente",
        font=("Arial", 15, "bold"),
        text_color=GRAFITE
    ).pack(
        anchor="w",
        pady=(0, 8)
    )

    seletor = ctk.CTkOptionMenu(
        area_config,
        values=list(AMBIENTES.keys()),
        fg_color=PINK,
        button_color=PINK,
        button_hover_color=PINK_HOVER,
        dropdown_fg_color=BRANCO,
        dropdown_hover_color=ROSA,
        dropdown_text_color=GRAFITE,
        text_color=BRANCO,
        font=("Arial", 14),
        dropdown_font=("Arial", 13),
        corner_radius=10,
        width=320,
        height=42
    )

    seletor.pack(anchor="w")

    ctk.CTkLabel(
        area_config,
        text="Links do ambiente",
        font=("Arial", 15, "bold"),
        text_color=GRAFITE
    ).pack(
        anchor="w",
        pady=(25, 8)
    )

    ctk.CTkLabel(
        area_config,
        text="Adicione um endereço por linha. Exemplo: https://www.google.com",
        font=("Arial", 12),
        text_color=CINZA
    ).pack(
        anchor="w",
        pady=(0, 10)
    )

    campo_links = ctk.CTkTextbox(
        area_config,
        height=270,
        corner_radius=12,
        border_width=1,
        border_color=ROSA,
        fg_color=BRANCO,
        text_color=GRAFITE,
        font=("Arial", 13),
        scrollbar_button_color=ROSA,
        scrollbar_button_hover_color=PINK
    )

    campo_links.pack(
        fill="both",
        expand=True
    )

    def carregar_links(ambiente):

        campo_links.delete("1.0", "end")

        links = AMBIENTES[ambiente]

        campo_links.insert(
            "1.0",
            "\n".join(links)
        )

    seletor.configure(command=carregar_links)

    carregar_links("Faculdade")

    area_botoes = ctk.CTkFrame(
        area_config,
        fg_color="transparent"
    )

    area_botoes.pack(
        fill="x",
        pady=(22, 0)
    )

    ctk.CTkLabel(
        area_botoes,
        text="As alterações serão salvas neste dispositivo.",
        font=("Arial", 12),
        text_color=CINZA
    ).pack(
        side="left",
        pady=10
    )

    def salvar_links():

        ambiente = seletor.get()

        texto = campo_links.get("1.0", "end").strip()

        novos_links = [
            link.strip()
            for link in texto.splitlines()
            if link.strip()
        ]

        if not novos_links:

            messagebox.showwarning(
                "BLOOM",
                "Adicione pelo menos um link."
            )

            return

        links_invalidos = [
            link
            for link in novos_links
            if not link.startswith(("https://", "http://"))
        ]

        if links_invalidos:

            messagebox.showwarning(
                "BLOOM",
                "Confira os links. Eles precisam começar com http:// ou https://."
            )

            return

        AMBIENTES[ambiente] = novos_links

        try:

            salvar_configuracoes()

            messagebox.showinfo(
                "BLOOM",
                f"Links de {ambiente} atualizados com sucesso!"
            )

        except OSError:

            messagebox.showerror(
                "BLOOM",
                "Não foi possível salvar as configurações."
            )

    ctk.CTkButton(
        area_botoes,
        text="Salvar alterações",
        font=("Arial", 14, "bold"),
        fg_color=PINK,
        hover_color=PINK_HOVER,
        text_color=BRANCO,
        corner_radius=12,
        width=205,
        height=44,
        command=salvar_links
    ).pack(side="right")


# ==========================================
# CENTRAL DE AUTOMAÇÕES
# ==========================================

def mostrar_automacoes():

    limpar_conteudo()
    atualizar_menu("Automações")

    cabecalho = ctk.CTkFrame(
        conteudo,
        fg_color="transparent"
    )

    cabecalho.pack(
        fill="x",
        padx=42,
        pady=(38, 8)
    )

    ctk.CTkLabel(
        cabecalho,
        text="Central de Automações",
        font=("Arial", 34, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w")

    ctk.CTkLabel(
        cabecalho,
        text="Organize seus compromissos diretamente pelo BLOOM.",
        font=("Arial", 20),
        text_color=GRAFITE
    ).pack(
        anchor="w",
        pady=(5, 0)
    )

    # CARTÃO DO FORMULÁRIO

    cartao = ctk.CTkFrame(
        conteudo,
        fg_color=ROSA_CARD,
        corner_radius=22,
        border_width=2,
        border_color=ROSA
    )

    cartao.pack(
        fill="both",
        expand=True,
        padx=42,
        pady=(25, 30)
    )

    area = ctk.CTkFrame(
        cartao,
        fg_color="transparent"
    )

    area.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=25
    )

    ctk.CTkLabel(
        area,
        text="Novo evento",
        font=("Arial", 24, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w")

    ctk.CTkLabel(
        area,
        text="Preencha as informações para adicionar um compromisso ao Google Calendar.",
        font=("Arial", 14),
        text_color=CINZA,
        wraplength=750,
        justify="left"
    ).pack(
        anchor="w",
        pady=(5, 22)
    )

    # TÍTULO

    ctk.CTkLabel(
        area,
        text="Título do evento",
        font=("Arial", 14, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w", pady=(0, 7))

    campo_titulo = ctk.CTkEntry(
        area,
        height=43,
        corner_radius=10,
        border_color=ROSA,
        fg_color=BRANCO,
        text_color=GRAFITE,
        placeholder_text="Ex.: Reunião, aula, consulta...",
        font=("Arial", 14)
    )

    campo_titulo.pack(fill="x", pady=(0, 17))

    # DATA

    ctk.CTkLabel(
        area,
        text="Data",
        font=("Arial", 14, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w", pady=(0, 7))

    campo_data = ctk.CTkEntry(
        area,
        height=43,
        corner_radius=10,
        border_color=ROSA,
        fg_color=BRANCO,
        text_color=GRAFITE,
        placeholder_text="DD/MM/AAAA",
        font=("Arial", 14)
    )

    campo_data.pack(fill="x", pady=(0, 17))

    # HORÁRIOS

    linha_horarios = ctk.CTkFrame(
        area,
        fg_color="transparent"
    )

    linha_horarios.pack(
        fill="x",
        pady=(0, 17)
    )

    linha_horarios.grid_columnconfigure(0, weight=1)
    linha_horarios.grid_columnconfigure(1, weight=1)

    quadro_inicio = ctk.CTkFrame(
        linha_horarios,
        fg_color="transparent"
    )

    quadro_inicio.grid(
        row=0,
        column=0,
        sticky="ew",
        padx=(0, 12)
    )

    quadro_fim = ctk.CTkFrame(
        linha_horarios,
        fg_color="transparent"
    )

    quadro_fim.grid(
        row=0,
        column=1,
        sticky="ew",
        padx=(12, 0)
    )

    ctk.CTkLabel(
        quadro_inicio,
        text="Horário de início",
        font=("Arial", 14, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w", pady=(0, 7))

    campo_inicio = ctk.CTkEntry(
        quadro_inicio,
        height=43,
        corner_radius=10,
        border_color=ROSA,
        fg_color=BRANCO,
        text_color=GRAFITE,
        placeholder_text="HH:MM",
        font=("Arial", 14)
    )

    campo_inicio.pack(fill="x")

    ctk.CTkLabel(
        quadro_fim,
        text="Horário de término",
        font=("Arial", 14, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w", pady=(0, 7))

    campo_fim = ctk.CTkEntry(
        quadro_fim,
        height=43,
        corner_radius=10,
        border_color=ROSA,
        fg_color=BRANCO,
        text_color=GRAFITE,
        placeholder_text="HH:MM",
        font=("Arial", 14)
    )

    campo_fim.pack(fill="x")

    # DESCRIÇÃO

    ctk.CTkLabel(
        area,
        text="Descrição (opcional)",
        font=("Arial", 14, "bold"),
        text_color=GRAFITE
    ).pack(anchor="w", pady=(0, 7))

    campo_descricao = ctk.CTkTextbox(
        area,
        height=100,
        corner_radius=10,
        border_width=1,
        border_color=ROSA,
        fg_color=BRANCO,
        text_color=GRAFITE,
        font=("Arial", 14)
    )

    campo_descricao.pack(
        fill="x",
        pady=(0, 18)
    )

    # STATUS

    status = ctk.CTkLabel(
        area,
        text="Preencha os dados para criar seu evento.",
        font=("Arial", 13),
        text_color=CINZA,
        anchor="w",
        justify="left",
        wraplength=750
    )

    status.pack(
        anchor="w",
        pady=(0, 12)
    )

    # LIMPAR FORMULÁRIO

    def limpar_formulario():

        campo_titulo.delete(0, "end")
        campo_data.delete(0, "end")
        campo_inicio.delete(0, "end")
        campo_fim.delete(0, "end")
        campo_descricao.delete("1.0", "end")

    # FORMATAR HORÁRIO RECEBIDO DO GOOGLE CALENDAR

    def formatar_horario(dado):

        if not dado:
            return "Horário não informado"

        if isinstance(dado, dict):
            dado = dado.get("dateTime") or dado.get("date")

        if not isinstance(dado, str):
            return "Horário não informado"

        try:

            data_hora = datetime.fromisoformat(
                dado.replace("Z", "+00:00")
            )

            return data_hora.strftime("%d/%m/%Y às %H:%M")

        except ValueError:

            return dado

    # CRIAR EVENTO

    def criar_evento():

        titulo = campo_titulo.get().strip()
        data = campo_data.get().strip()
        horario_inicio = campo_inicio.get().strip()
        horario_fim = campo_fim.get().strip()
        descricao = campo_descricao.get("1.0", "end").strip()

        if not titulo or not data or not horario_inicio or not horario_fim:

            messagebox.showwarning(
                "BLOOM",
                "Preencha o título, a data e os horários do evento."
            )

            return

        try:

            data_evento = datetime.strptime(
                data,
                "%d/%m/%Y"
            ).date()

            inicio = datetime.strptime(
                horario_inicio,
                "%H:%M"
            ).time()

            fim = datetime.strptime(
                horario_fim,
                "%H:%M"
            ).time()

        except ValueError:

            messagebox.showwarning(
                "BLOOM",
                "Confira a data e os horários.\n\n"
                "Data: DD/MM/AAAA\n"
                "Horário: HH:MM"
            )

            return

        inicio_completo = datetime.combine(
            data_evento,
            inicio
        )

        fim_completo = datetime.combine(
            data_evento,
            fim
        )

        if fim_completo <= inicio_completo:

            messagebox.showwarning(
                "BLOOM",
                "O horário de término precisa ser posterior ao horário de início. "
                "Para eventos que atravessam a meia-noite, escolha outro intervalo."
            )

            return

        inicio_iso = inicio_completo.strftime(
            "%Y-%m-%dT%H:%M:%S"
        ) + "-03:00"

        fim_iso = fim_completo.strftime(
            "%Y-%m-%dT%H:%M:%S"
        ) + "-03:00"

        dados_evento = {
            "origem": "BLOOM",
            "acao": "criar_evento",
            "titulo": titulo,
            "inicio": inicio_iso,
            "fim": fim_iso,
            "descricao": descricao
        }

        botao_criar.configure(state="disabled")

        status.configure(
            text="Aguardando confirmação do Google Calendar...",
            text_color=GRAFITE
        )

        def enviar():

            resultado = n8n.enviar(dados_evento)

            def atualizar_resultado():

                if not janela.winfo_exists():
                    return

                botao_criar.configure(state="normal")

                if resultado.get("sucesso"):

                    evento = resultado.get("evento", {})

                    titulo_confirmado = (
                        evento.get("titulo") or titulo
                    )

                    inicio_confirmado = formatar_horario(
                        evento.get("inicio")
                    )

                    status.configure(
                        text=(
                            "✓ EVENTO CRIADO COM SUCESSO!\n"
                            f"{titulo_confirmado}\n"
                            f"{inicio_confirmado}"
                        ),
                        text_color="#23834A"
                    )

                    limpar_formulario()

                else:

                    erro = resultado.get(
                        "erro",
                        "Não foi possível confirmar a criação do evento."
                    )

                    status.configure(
                        text=f"✕ FALHA NA CRIAÇÃO DO EVENTO\n{erro}",
                        text_color="#C03955"
                    )

            janela.after(
                0,
                atualizar_resultado
            )

        threading.Thread(
            target=enviar,
            daemon=True
        ).start()

    # BOTÕES

    area_botoes = ctk.CTkFrame(
        area,
        fg_color="transparent"
    )

    area_botoes.pack(
        fill="x",
        pady=(5, 0)
    )

    botao_criar = ctk.CTkButton(
        area_botoes,
        text="＋  Criar evento",
        font=("Arial", 14, "bold"),
        fg_color=PINK,
        hover_color=PINK_HOVER,
        text_color=BRANCO,
        corner_radius=12,
        width=205,
        height=46,
        command=criar_evento
    )

    botao_criar.pack(side="left")

    ctk.CTkButton(
        area_botoes,
        text="Limpar campos",
        font=("Arial", 14),
        fg_color=BRANCO,
        hover_color=ROSA,
        text_color=GRAFITE,
        border_width=1,
        border_color=ROSA,
        corner_radius=12,
        width=155,
        height=46,
        command=limpar_formulario
    ).pack(
        side="left",
        padx=(12, 0)
    )


# ==========================================
# AÇÕES DOS BOTÕES DO MENU
# ==========================================

criar_botao_menu(
    "⌂   Início",
    mostrar_inicio,
    "Início"
)

criar_botao_menu(
    "🎓   Faculdade",
    lambda: executar_ambiente("Faculdade", abrir_faculdade),
    "Faculdade"
)

criar_botao_menu(
    "📚   Estudo pessoal",
    lambda: executar_ambiente("Estudo pessoal", abrir_estudo_pessoal),
    "Estudo pessoal"
)

criar_botao_menu(
    "☀️   Começar o dia",
    lambda: executar_ambiente("Começar o dia", abrir_comecar_dia),
    "Começar o dia"
)

criar_botao_menu(
    "💻   Desenvolvimento",
    lambda: executar_ambiente("Desenvolvimento", abrir_desenvolvimento),
    "Desenvolvimento"
)

criar_botao_menu(
    "⚡   Central de automações",
    mostrar_automacoes,
    "Automações"
)

# NOVO BOTÃO: MINHA AGENDA

criar_botao_menu(
    "📅   Minha agenda",
    abrir_google_agenda,
    "Minha agenda"
)


ctk.CTkFrame(
    menu,
    height=2,
    fg_color=ROSA
).pack(
    fill="x",
    padx=28,
    pady=24
)


criar_botao_menu(
    "⚙️   Configurações",
    mostrar_configuracoes,
    "Configurações"
)


# ==========================================
# INICIAR NA TELA INICIAL
# ==========================================

mostrar_inicio()

janela.mainloop()
