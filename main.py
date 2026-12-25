# -*- coding: utf-8 -*-
"""
🧰 CaniveteDevico — Gerador de dados para desenvolvedores

Abas:
  🔐 Senhas       — senhas seguras com medidor de entropia
  💳 Cartões      — números de TESTE com dígito verificador de Luhn
  🆔 CPF & CNPJ   — documentos fictícios com dígitos verificadores válidos
  👤 Dados fake   — nome, e-mail, telefone, cidade, nascimento, empresa
  🧬 UUID         — UUID v4
  📄 Lorem Ipsum  — parágrafos de texto de exemplo
  #️⃣ Hashes       — MD5, SHA-1, SHA-256, SHA-512
  🔤 Base64      — codificar / decodificar
  🕐 Timestamp    — Unix ↔ data/hora (com hora de Brasília)
  🎨 Cores        — cores aleatórias em HEX e RGB

IMPORTANTE: todos os dados gerados são FICTÍCIOS e servem apenas para
testes de software. CPFs/CNPJs têm dígitos verificadores válidos, mas
não pertencem a pessoas ou empresas reais; os cartões passam na
validação de Luhn, mas não correspondem a contas reais.

Só usa bibliotecas padrão — não precisa instalar nada.
Como executar: python dev_toolkit.py
"""

import base64
import calendar
import csv
import hashlib
import json
import math
import secrets
import string
import tkinter as tk
import uuid as uuidlib
from datetime import datetime, timezone, timedelta
from tkinter import ttk, messagebox, filedialog

# --------------------------------------------------------------------------
# Temas: "escuro" é o padrão; "claro" fica disponível no botão de alternação.
# TTK usa o tema "clam", o único embutido que aceita cores de fundo/linhas.
# --------------------------------------------------------------------------
TEMAS = {
    "escuro": {
        "fundo":       "#1e1f26",   # janela
        "painel":      "#262833",   # quadros de configuração
        "campo":       "#2f3240",   # entradas de texto
        "campo_ativo": "#3a3e50",   # entrada em foco
        "texto":       "#e8eaf0",   # texto principal
        "texto_suave": "#8b90a0",   # dicas, rodapé
        "tabela":      "#262833",   # fundo da tabela de resultados
        "linha_sel":   "#34495e",   # linha selecionada
        "acento":      "#3498db",   # botão primário
        "acento_ativo": "#2980b9",
        "sucesso":     "#2ecc71",   # botão verde (copiar)
        "sucesso_ativo": "#27ae60",
        "laranja":     "#e67e22",   # botão salvar
        "laranja_ativo": "#d35400",
        "vermelho":    "#e74c3c",   # botão limpar
        "vermelho_ativo": "#c0392b",
        "titulo":      "#7fb3ff",   # título do cabeçalho
    },
    "claro": {
        "fundo":       "#f5f6fa",
        "painel":      "#eceef5",
        "campo":       "#ffffff",
        "campo_ativo": "#ffffff",
        "texto":       "#2c3e50",
        "texto_suave": "#7f8c8d",
        "tabela":      "#ffffff",
        "linha_sel":   "#cce5f7",
        "acento":      "#3498db",
        "acento_ativo": "#2980b9",
        "sucesso":     "#2ecc71",
        "sucesso_ativo": "#27ae60",
        "laranja":     "#e67e22",
        "laranja_ativo": "#d35400",
        "vermelho":    "#e74c3c",
        "vermelho_ativo": "#c0392b",
        "titulo":      "#2980b9",
    },
}

COR_FUNDO = TEMAS["escuro"]["fundo"]
COR_TEXTO = TEMAS["escuro"]["texto"]

# Logo oficial do app (PNG 64px em Base64) — mantém o arquivo único.
LOGO_B64 = (
    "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"
)


def carregar_logo_tk():
    """Decodifica a logo embutida e retorna (PhotoImage, bytes do PNG).

    O Tcl/Tk 8.6+ aceita PNG via PhotoImage(data=base64). Retorna
    (None, None) em Tk muito antigo — a logo simplesmente não aparece.
    """
    dados = base64.b64decode(LOGO_B64)
    try:
        img = tk.PhotoImage(data=LOGO_B64)
        return img, dados
    except tk.TclError:
        return None, None

# ===========================================================================
# SEÇÃO 1: LÓGICA PURA DE GERAÇÃO (sem interface — testável isoladamente)
# ===========================================================================

# --------------------------------------------------------------- Senhas ----
CARACTERES_AMBIGUOS = "Il1O0o|`'\"S5B8Z2G6q9"


def gerar_senha(tamanho: int, usar_letras: bool, usar_digitos: bool,
                usar_simbolos: bool, maiusculas: bool = True,
                minusculas: bool = True, excluir_ambiguos: bool = False,
                excluir_custom: str = "") -> str:
    """Gera uma senha criptograficamente segura com secrets."""
    pool = ""
    if usar_letras:
        if maiusculas:
            pool += string.ascii_uppercase
        if minusculas:
            pool += string.ascii_lowercase
    if usar_digitos:
        pool += string.digits
    if usar_simbolos:
        pool += string.punctuation

    if not pool:
        raise ValueError("Selecione pelo menos um tipo de caractere.")

    if excluir_ambiguos:
        excluir_custom += CARACTERES_AMBIGUOS

    if excluir_custom:
        excluir = set(excluir_custom)
        pool = "".join(c for c in pool if c not in excluir)
        if not pool:
            raise ValueError("Todos os caracteres foram excluídos. "
                             "Reduza as exclusões.")

    return "".join(secrets.choice(pool) for _ in range(tamanho))


def entropia_bits(tamanho: int, usar_letras: bool, usar_digitos: bool,
                  usar_simbolos: bool, maiusculas: bool = True,
                  minusculas: bool = True, excluir_ambiguos: bool = False,
                  excluir_custom: str = "") -> float:
    """Entropia estimada em bits: tamanho * log2(tamanho do pool)."""
    pool = 0
    if usar_letras:
        if maiusculas:
            pool += 26
        if minusculas:
            pool += 26
    if usar_digitos:
        pool += 10
    if usar_simbolos:
        pool += len(string.punctuation)

    if excluir_ambiguos:
        pool -= len(set(CARACTERES_AMBIGUOS))
    if excluir_custom:
        pool -= len(set(excluir_custom) & set(
            string.ascii_letters + string.digits + string.punctuation))
    pool = max(pool, 0)

    return tamanho * math.log2(pool) if pool > 1 else 0.0


def classificar_forca(bits: float):
    """Classificação simples baseada na entropia."""
    if bits < 40:
        return ("Fraca", "#d9534f")
    elif bits < 60:
        return ("Média", "#f0ad4e")
    elif bits < 90:
        return ("Forte", "#5bc0de")
    else:
        return ("Muito forte", "#5cb85c")


# -------------------------------------------------------------- Cartões ----
def _digito_luhn(parcial: str) -> str:
    """Calcula o dígito verificador de Luhn para complementar 'parcial'."""
    total = 0
    for i, ch in enumerate(reversed(parcial)):
        d = int(ch)
        if i % 2 == 0:  # posição que será dobrada no número completo
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return str((10 - total % 10) % 10)


def validar_luhn(numero: str) -> bool:
    """Valida um número de cartão pelo algoritmo de Luhn."""
    d = "".join(c for c in str(numero) if c.isdigit())
    if len(d) < 2:
        return False
    soma = 0
    for i, ch in enumerate(reversed(d)):
        v = int(ch)
        if i % 2 == 1:
            v *= 2
            if v > 9:
                v -= 9
        soma += v
    return soma % 10 == 0


# Prefixos/BINs públicos e conhecidos de cada bandeira.
MARCAS_CARTAO = {
    "Visa":            {"prefixos": ["4"],
                       "tamanho": 16, "cvv": 3},
    "Mastercard":      {"prefixos": [str(i) for i in range(51, 56)] +
                        [str(i) for i in range(2221, 2721)],
                       "tamanho": 16, "cvv": 3},
    "American Express": {"prefixos": ["34", "37"],
                         "tamanho": 15, "cvv": 4},
    "Elo":             {"prefixos": ["401178", "431274", "438935", "451416",
                                     "457393", "504175", "506699", "627780",
                                     "636297", "636368"],
                       "tamanho": 16, "cvv": 3},
    "Hipercard":       {"prefixos": ["606282"],
                       "tamanho": 16, "cvv": 3},
    "Diners Club":     {"prefixos": ["300", "301", "302", "303", "304",
                                     "305", "36", "38"],
                       "tamanho": 14, "cvv": 3},
    "Discover":        {"prefixos": ["6011", "65"],
                       "tamanho": 16, "cvv": 3},
}


def gerar_cartoes(quantidade: int = 5, marca: str = "aleatoria",
                  formatar: bool = True) -> list:
    """Gera cartões de TESTE: passam no Luhn, mas não existem de verdade."""
    resultado = []
    for _ in range(quantidade):
        m = marca if marca != "aleatoria" else secrets.choice(
            list(MARCAS_CARTAO))
        conf = MARCAS_CARTAO[m]
        prefixo = secrets.choice(conf["prefixos"])
        corpo = prefixo + "".join(
            secrets.choice(string.digits)
            for _ in range(conf["tamanho"] - 1 - len(prefixo)))
        numero = corpo + _digito_luhn(corpo)

        if formatar:
            numero_exib = " ".join(
                numero[i:i + 4] for i in range(0, len(numero), 4))
        else:
            numero_exib = numero

        ano = datetime.now().year + 1 + secrets.randbelow(6)
        mes = 1 + secrets.randbelow(12)
        validade = f"{mes:02d}/{ano}"
        cvv = "".join(secrets.choice(string.digits)
                      for _ in range(conf["cvv"]))
        titular = gerar_nome().upper()

        resultado.append({
            "numero": numero_exib,
            "marca": m,
            "validade": validade,
            "cvv": cvv,
            "titular": titular,
        })
    return resultado


# ------------------------------------------------------------------ CPF ----
def _cpf_digitos() -> str:
    """11 dígitos de um CPF com DVs calculados (aleatório, fictício)."""
    nove = [secrets.randbelow(10) for _ in range(9)]
    soma = sum(d * (10 - i) for i, d in enumerate(nove))
    dv1 = (soma * 10) % 11
    dv1 = 0 if dv1 == 10 else dv1
    dez = nove + [dv1]
    soma = sum(d * (11 - i) for i, d in enumerate(dez))
    dv2 = (soma * 10) % 11
    dv2 = 0 if dv2 == 10 else dv2
    return "".join(str(c) for c in dez + [dv2])


def mascarar_cpf(digitos: str) -> str:
    return f"{digitos[0:3]}.{digitos[3:6]}.{digitos[6:9]}-{digitos[9:11]}"


def gerar_cpf(mascarado: bool = True) -> str:
    d = _cpf_digitos()
    return mascarar_cpf(d) if mascarado else d


def validar_cpf(cpf: str) -> bool:
    """Valida os dígitos verificadores de um CPF (matemática oficial)."""
    d = "".join(c for c in str(cpf) if c.isdigit())
    if len(d) != 11 or d == d[0] * 11:
        return False

    def dv(parcial, peso_inicial):
        soma = sum(int(c) * p
                   for c, p in zip(parcial, range(peso_inicial, 1, -1)))
        r = (soma * 10) % 11
        return 0 if r == 10 else r

    return dv(d[:9], 10) == int(d[9]) and dv(d[:10], 11) == int(d[10])


# ----------------------------------------------------------------- CNPJ ----
def _cnpj_digitos() -> str:
    """14 dígitos de um CNPJ com DVs calculados (aleatório, fictício)."""
    base = [secrets.randbelow(10) for _ in range(8)] + [0, 0, 0, 1]
    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    pesos2 = [6] + pesos1

    def dv(parcial, pesos):
        soma = sum(int(c) * p for c, p in zip(parcial, pesos))
        r = soma % 11
        return 0 if r < 2 else 11 - r

    doze = base + [dv(base, pesos1)]
    return "".join(str(c) for c in doze + [dv(doze, pesos2)])


def mascarar_cnpj(digitos: str) -> str:
    return (f"{digitos[0:2]}.{digitos[2:5]}.{digitos[5:8]}/"
            f"{digitos[8:12]}-{digitos[12:14]}")


def gerar_cnpj(mascarado: bool = True) -> str:
    d = _cnpj_digitos()
    return mascarar_cnpj(d) if mascarado else d


def validar_cnpj(cnpj: str) -> bool:
    """Valida os dígitos verificadores de um CNPJ (matemática oficial)."""
    d = "".join(c for c in str(cnpj) if c.isdigit())
    if len(d) != 14 or d == d[0] * 14:
        return False
    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    pesos2 = [6] + pesos1

    def dv(parcial, pesos):
        soma = sum(int(c) * p for c, p in zip(parcial, pesos))
        r = soma % 11
        return 0 if r < 2 else 11 - r

    return dv(d[:12], pesos1) == int(d[12]) and dv(d[:13], pesos2) == int(d[13])


# ----------------------------------------------------------- Dados fake ----
NOMES = ["Ana", "Bruno", "Carla", "Gabriel", "Lucas", "Marcos", "Fernanda",
         "Juliana", "Patricia", "Rafaela", "Beatriz", "Camila", "Carlos",
         "Eduardo", "Felipe", "Gustavo", "Henrique", "Isabela", "Joana",
         "Leandro", "Marcela", "Natalia", "Otavio", "Paulo", "Renata",
         "Sofia", "Thiago", "Vitor", "William", "Diego", "Larissa",
         "Vanessa", "Rodrigo", "Tatiana", "Wagner", "Yasmin"]

SOBRENOMES = ["Silva", "Santos", "Oliveira", "Souza", "Pereira", "Costa",
              "Almeida", "Ferreira", "Rodrigues", "Gomes", "Martins",
              "Barbosa", "Ribeiro", "Carvalho", "Lima", "Araujo", "Moraes",
              "Nascimento", "Andrade", "Moreira", "Cardoso", "Teixeira",
              "Correia", "Monteiro", "Novaes"]

CIDADES = ["Sao Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba",
           "Porto Alegre", "Salvador", "Recife", "Fortaleza", "Campinas",
           "Florianopolis", "Goiania", "Brasilia", "Manaus", "Natal",
           "Vitoria", "Cuiaba"]

DOMINIOS = ["gmail.com", "outlook.com", "hotmail.com", "yahoo.com.br",
            "empresa.com.br", "mail.com"]

DDDS = [11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 24, 27, 31, 32, 34,
        41, 42, 47, 48, 51, 54, 61, 62, 65, 67, 71, 75, 79, 81, 82, 84,
        85, 91, 92]

EMPRESAS_BASE = ["Nova", "Alpha", "Orion", "Delta", "Vortex", "Nimbus",
                 "Sirius", "Atlas", "Prisma", "Zenit", "Quanta", "Solaris",
                 "Fusion", "Vertex", "Lumen", "Terra", "Mandala", "Polar"]

EMPRESAS_TIPO = ["Tech", "Digital", "Systems", "Softech", "Labs",
                 "Consulting", "Info", "Solutions"]

EMPRESAS_NATUREZA = ["LTDA", "S.A.", "ME", "Eireli"]


def gerar_nome() -> str:
    return f"{secrets.choice(NOMES)} {secrets.choice(SOBRENOMES)}"


def gerar_pessoa() -> dict:
    """Pessoa fictícia completa para popular formulários de teste."""
    nome = gerar_nome()
    primeiro, ultimo = nome.split(" ", 1)
    sufixo = str(secrets.randbelow(90) + 10)
    email = (f"{primeiro.lower()}.{ultimo.lower()}{sufixo}@"
             f"{secrets.choice(DOMINIOS)}")
    ddd = secrets.choice(DDDS)
    telefone = (f"({ddd}) 9"
                + "".join(secrets.choice(string.digits) for _ in range(4))
                + "-"
                + "".join(secrets.choice(string.digits) for _ in range(4)))
    ano = 1965 + secrets.randbelow(40)
    mes = 1 + secrets.randbelow(12)
    dia = 1 + secrets.randbelow(28)
    nascimento = f"{dia:02d}/{mes:02d}/{ano}"
    empresa = (f"{secrets.choice(EMPRESAS_BASE)} "
               f"{secrets.choice(EMPRESAS_TIPO)} "
               f"{secrets.choice(EMPRESAS_NATUREZA)}")
    return {"nome": nome, "email": email, "telefone": telefone,
            "cidade": secrets.choice(CIDADES), "nascimento": nascimento,
            "empresa": empresa}


# ----------------------------------------------------------------- UUID ----
def gerar_uuids(quantidade: int = 10, maiusculas: bool = False) -> list:
    """UUIDs v4 (aleatórios). Retorna lista de (padrao, sem_hifens)."""
    resultado = []
    for _ in range(quantidade):
        u = str(uuidlib.uuid4())
        if maiusculas:
            u = u.upper()
        resultado.append((u, u.replace("-", "")))
    return resultado


# ---------------------------------------------------------------- Lorem ----
LOREM_PALAVRAS = ["lorem", "ipsum", "dolor", "sit", "amet", "consectetur",
                  "adipiscing", "elit", "sed", "do", "eiusmod", "tempor",
                  "incididunt", "ut", "labore", "et", "dolore", "magna",
                  "aliqua", "enim", "ad", "minim", "veniam", "quis",
                  "nostrud", "exercitation", "ullamco", "laboris", "nisi",
                  "aliquip", "ex", "ea", "commodo", "consequat", "duis",
                  "aute", "irure", "in", "reprehenderit", "voluptate",
                  "velit", "esse", "cillum", "fugiat", "nulla", "pariatur",
                  "excepteur", "sint", "occaecat", "cupidatat", "non",
                  "proident", "sunt", "culpa", "qui", "officia", "deserunt",
                  "mollit", "anim", "id", "est"]


def gerar_lorem(paragrafos: int = 3, frases_por_paragrafo: int = 4) -> list:
    """Parágrafos de lorem ipsum. Retorna lista de strings."""
    def frase():
        n = 6 + secrets.randbelow(9)
        palavras = [secrets.choice(LOREM_PALAVRAS) for _ in range(n)]
        return " ".join(palavras).capitalize() + "."

    resultado = []
    for _ in range(paragrafos):
        resultado.append(" ".join(frase()
                                 for _ in range(frases_por_paragrafo)))
    return resultado


# ------------------------------------------------------------ Utilidades ----
def base64_codificar(texto: str) -> str:
    return base64.b64encode(texto.encode("utf-8")).decode("ascii")


def base64_decodificar(texto: str) -> str:
    try:
        return base64.b64decode(texto.strip(), validate=True).decode("utf-8")
    except Exception:
        raise ValueError("Texto não é um Base64 válido.")


def gerar_hashes(texto: str) -> list:
    """Hashes mais comuns de um texto: [(algoritmo, hexdigest), ...]."""
    if not texto:
        raise ValueError("Digite ou cole um texto para gerar os hashes.")
    dados = texto.encode("utf-8")
    return [
        ("MD5", hashlib.md5(dados).hexdigest()),
        ("SHA-1", hashlib.sha1(dados).hexdigest()),
        ("SHA-256", hashlib.sha256(dados).hexdigest()),
        ("SHA-512", hashlib.sha512(dados).hexdigest()),
    ]


def unix_para_data(ts: int) -> dict:
    """Converte timestamp Unix (segundos) em vários formatos."""
    dt = datetime.fromtimestamp(ts, tz=timezone.utc)
    dt_brt = dt - timedelta(hours=3)
    return {
        "unix": str(ts),
        "legivel_utc": dt.strftime("%d/%m/%Y %H:%M:%S"),
        "legivel_brt": dt_brt.strftime("%d/%m/%Y %H:%M:%S"),
        "iso": dt.isoformat(),
    }


def data_para_unix(texto: str) -> int:
    """Converte '15/12/2026', '2026-12-15' etc. (UTC) em timestamp Unix."""
    formatos = ["%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d",
                "%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%Y"]
    for fmt in formatos:
        try:
            dt = datetime.strptime(texto.strip(), fmt)
            return calendar.timegm(dt.timetuple())
        except ValueError:
            continue
    raise ValueError("Formato não reconhecido. Use 15/12/2026, "
                     "15/12/2026 14:30, 2026-12-15 ou 2026-12-15 14:30:00.")


def gerar_cores(quantidade: int = 10) -> list:
    """Cores aleatórias como pares (HEX, RGB)."""
    resultado = []
    for _ in range(quantidade):
        r, g, b = (secrets.randbelow(256) for _ in range(3))
        resultado.append((f"#{r:02X}{g:02X}{b:02X}", f"rgb({r}, {g}, {b})"))
    return resultado
# ===========================================================================
# SEÇÃO 2: INTERFACE GRÁFICA (tema escuro por padrão, com alternância)
# ===========================================================================

FONTE = ("Segoe UI", 10)

# Tema em uso (referência viva — a alternância atualiza este dicionário)
TEMA = dict(TEMAS["escuro"])

# Botões registrados para repintar na troca de tema:
# cada item é (widget, papel), onde papel ∈ {acento, sucesso, laranja, vermelho}
_BOTOES = []


def identificar_bandeira(numero: str) -> str:
    """Identifica a bandeira pelo prefixo (BIN) do número."""
    d = "".join(c for c in str(numero) if c.isdigit())
    if len(d) < 4:
        return "Desconhecida"
    for p in MARCAS_CARTAO["Elo"]["prefixos"]:
        if d.startswith(p):
            return "Elo"
    if d.startswith("606282"):
        return "Hipercard"
    if d.startswith("4"):
        return "Visa"
    if d[:2] in ("34", "37"):
        return "American Express"
    if d[:2] in ("36", "38") or d[:3] in ("300", "301", "302", "303",
                                          "304", "305"):
        return "Diners Club"
    if d.startswith("6011") or d.startswith("65"):
        return "Discover"
    if d[:2] in [str(i) for i in range(51, 56)] or \
            (d[:4].isdigit() and 2221 <= int(d[:4]) <= 2720):
        return "Mastercard"
    return "Desconhecida"


def botao(master, texto, comando, papel="sucesso"):
    """Cria um botão colorido. 'papel' define a cor conforme o tema."""
    b = tk.Button(master, text=texto, command=comando,
                  bg=TEMA[papel], fg="white",
                  activebackground=TEMA[papel + "_ativo"],
                  activeforeground="white", cursor="hand2",
                  relief="flat", padx=10, pady=3, font=FONTE)
    _BOTOES.append((b, papel))
    return b


def rotulo(master, texto, suave=False, **kw):
    """Cria um tk.Label já com as cores do tema atual. 'fundo_painel'
    troca o fundo (ex.: dentro de um LabelFrame de configurações) e
    'font' substitui a fonte padrão."""
    kw.setdefault("bg", kw.pop("fundo_painel", TEMA["fundo"]))
    if suave:
        kw.setdefault("fg", TEMA["texto_suave"])
    else:
        kw.setdefault("fg", TEMA["texto"])
    kw.setdefault("font", FONTE)
    return tk.Label(master, text=texto, **kw)


def quadro_config(master, titulo=" Configurações "):
    """LabelFrame padronizado para a área de configurações de cada aba."""
    return tk.LabelFrame(master, text=titulo, font=FONTE, padx=10, pady=6,
                         bg=TEMA["painel"], fg=TEMA["texto"])


def configurar_estilos_ttk(raiz):
    """Aplica as cores do tema atual aos widgets ttk (estilo 'clam',
    o único embutido que aceita trocar as cores de fundo)."""
    s = ttk.Style(raiz)
    try:
        s.theme_use("clam")
    except tk.TclError:
        pass

    s.configure("TNotebook", background=TEMA["fundo"], borderwidth=0)
    s.configure("TNotebook.Tab", background=TEMA["fundo"],
                foreground=TEMA["texto_suave"], padding=(12, 5),
                font=FONTE)
    s.map("TNotebook.Tab",
          background=[("selected", TEMA["painel"])],
          foreground=[("selected", TEMA["texto"])])

    s.configure("Treeview", background=TEMA["tabela"],
                fieldbackground=TEMA["tabela"],
                foreground=TEMA["texto"], borderwidth=0, font=FONTE)
    s.configure("Treeview.Heading", background=TEMA["painel"],
                foreground=TEMA["texto"], relief="flat", font=FONTE)
    s.map("Treeview",
          background=[("selected", TEMA["linha_sel"])],
          foreground=[("selected", TEMA["texto"])])
    s.map("Treeview.Heading", background=[("active", TEMA["painel"])])

    s.configure("TSpinbox", background=TEMA["campo"],
                fieldbackground=TEMA["campo"], foreground=TEMA["texto"],
                arrowcolor=TEMA["texto"], bordercolor=TEMA["campo"],
                lightcolor=TEMA["campo"], darkcolor=TEMA["campo"])
    s.map("TSpinbox", fieldbackground=[("focus", TEMA["campo_ativo"])])

    s.configure("TCombobox", background=TEMA["campo"],
                fieldbackground=TEMA["campo"], foreground=TEMA["texto"],
                arrowcolor=TEMA["texto"], lightcolor=TEMA["campo"],
                darkcolor=TEMA["campo"])
    s.map("TCombobox",
          fieldbackground=[("readonly", TEMA["campo"])],
          foreground=[("readonly", TEMA["texto"])])

    s.configure("Horizontal.TScale", background=TEMA["acento"],
                troughcolor=TEMA["campo"], bordercolor=TEMA["campo"])
    s.configure("Horizontal.TProgressbar", background=TEMA["acento"],
                troughcolor=TEMA["campo"], bordercolor=TEMA["campo"])
    s.configure("Vertical.TScrollbar", background=TEMA["campo"],
                troughcolor=TEMA["fundo"], bordercolor=TEMA["fundo"])
    s.configure("Horizontal.TScrollbar", background=TEMA["campo"],
                troughcolor=TEMA["fundo"], bordercolor=TEMA["fundo"])


def repintar(widget, fundo=None):
    """Repinta recursivamente a árvore de widgets com o tema atual.

    Frames herdam a cor de fundo do pai; LabelFrames reiniciam com a cor
    de painel. Labels só trocam de cor quando estão na cor padrão de
    texto — labels com cor própria (medidor de força, validadores) são
    mantidos.
    """
    if fundo is None:
        fundo = TEMA["fundo"]
    classe = widget.winfo_class()
    try:
        if classe == "LabelFrame":
            widget.config(bg=TEMA["painel"], fg=TEMA["texto"])
        elif classe == "Label":
            atual = str(widget.cget("fg"))
            if atual in ("#000000", "black", "#e8eaf0", "#2c3e50",
                         "SystemButtonText", "SystemControlText"):
                widget.config(fg=TEMA["texto"])
            widget.config(bg=fundo)
        elif classe == "Checkbutton":
            widget.config(bg=fundo, fg=TEMA["texto"],
                          activebackground=fundo,
                          selectcolor=TEMA["campo"])
        elif classe == "Frame":
            widget.config(bg=fundo)
        elif classe in ("Entry", "Text"):
            widget.config(bg=TEMA["campo"], fg=TEMA["texto"],
                         insertbackground=TEMA["texto"])
    except tk.TclError:
        pass  # widget sem a opção correspondente
    for filho in widget.winfo_children():
        repintar(filho, TEMA["painel"] if classe == "LabelFrame" else fundo)


class PainelResultados(tk.Frame):
    """Painel reutilizável: tabela de resultados + copiar / salvar /
    limpar. Todas as abas usam este componente."""

    def __init__(self, master, colunas, larguras=None, altura=8):
        super().__init__(master, bg=TEMA["fundo"])
        self.colunas = colunas
        larguras = larguras or [max(80, 560 // len(colunas))] * len(colunas)

        caixa = tk.LabelFrame(self, text=" Resultados ", font=FONTE,
                              bg=TEMA["painel"], fg=TEMA["texto"], padx=6,
                              pady=6)
        caixa.pack(fill="both", expand=True)

        self.lista = ttk.Treeview(caixa, columns=colunas,
                                  show="headings", height=altura,
                                  selectmode="extended")
        for i, c in enumerate(colunas):
            self.lista.heading(c, text=c.capitalize())
            self.lista.column(c, width=larguras[i], anchor="w")
        sb = ttk.Scrollbar(caixa, orient="vertical",
                           command=self.lista.yview)
        self.lista.configure(yscrollcommand=sb.set)
        self.lista.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        self.lista.bind("<Double-1>", lambda e: self.copiar(True))

        barra = tk.Frame(self, bg=TEMA["fundo"])
        barra.pack(fill="x", pady=(4, 0))
        botao(barra, "📋 Copiar selecionadas",
              lambda: self.copiar(True)).pack(side="left")
        botao(barra, "📋 Copiar todas",
              lambda: self.copiar(False)).pack(side="left", padx=4)
        botao(barra, "💾 TXT", self.salvar_txt,
              "laranja").pack(side="left")
        botao(barra, "💾 CSV", self.salvar_csv,
              "laranja").pack(side="left", padx=4)
        botao(barra, "💾 JSON", self.salvar_json,
              "laranja").pack(side="left")
        botao(barra, "🗑 Limpar", self.limpar,
              "vermelho").pack(side="right")

    # ---------- dados ----------

    def definir(self, linhas, tags=None):
        """Substitui o conteúdo da tabela. 'linhas' é uma lista de tuplas;
        'tags' (opcional) aplica cores por linha, como na aba Cores."""
        self.lista.delete(*self.lista.get_children())
        for i, linha in enumerate(linhas):
            tg = (tags[i],) if tags and tags[i] else ()
            self.lista.insert("", "end",
                              values=[str(v) for v in linha], tags=tg)

    def obter(self):
        return [self.lista.item(i)["values"]
                for i in self.lista.get_children()]

    def selecionadas(self):
        return [self.lista.item(i)["values"]
                for i in self.lista.selection()]

    # ---------- ações ----------

    def copiar(self, so_selecionadas=False):
        dados = self.selecionadas() if so_selecionadas else self.obter()
        if not dados:
            messagebox.showinfo("Aviso",
                                "Nada para copiar — gere dados primeiro.")
            return
        texto = "\n".join("\t".join(str(c) for c in linha)
                          for linha in dados)
        self.clipboard_clear()
        self.clipboard_append(texto)
        messagebox.showinfo("Copiado!",
                            f"{len(dados)} linha(s) copiada(s) para a "
                            "área de transferência.")

    def _caminho(self, ext):
        return filedialog.asksaveasfilename(
            defaultextension=ext,
            filetypes=[("Arquivo", f"*{ext}")],
            initialfile=f"dados_{datetime.now():%Y%m%d_%H%M%S}{ext}")

    def salvar_txt(self):
        dados = self.obter()
        if not dados:
            messagebox.showinfo("Aviso", "Gere dados primeiro.")
            return
        arq = self._caminho(".txt")
        if not arq:
            return
        with open(arq, "w", encoding="utf-8") as f:
            f.write(" | ".join(self.colunas).upper() + "\n")
            f.write("-" * 60 + "\n")
            for linha in dados:
                f.write(" | ".join(str(c) for c in linha) + "\n")
        messagebox.showinfo("Salvo!", f"Dados salvos em:\n{arq}")

    def salvar_csv(self):
        dados = self.obter()
        if not dados:
            messagebox.showinfo("Aviso", "Gere dados primeiro.")
            return
        arq = self._caminho(".csv")
        if not arq:
            return
        with open(arq, "w", encoding="utf-8", newline="") as f:
            escritor = csv.writer(f, delimiter=";")
            escritor.writerow(self.colunas)
            for linha in dados:
                escritor.writerow([str(c) for c in linha])
        messagebox.showinfo("Salvo!", f"Dados salvos em:\n{arq}")

    def salvar_json(self):
        dados = self.obter()
        if not dados:
            messagebox.showinfo("Aviso", "Gere dados primeiro.")
            return
        arq = self._caminho(".json")
        if not arq:
            return
        registros = [dict(zip(self.colunas, [str(c) for c in linha]))
                     for linha in dados]
        with open(arq, "w", encoding="utf-8") as f:
            json.dump(registros, f, ensure_ascii=False, indent=2)
        messagebox.showinfo("Salvo!", f"Dados salvos em:\n{arq}")

    def limpar(self):
        self.lista.delete(*self.lista.get_children())


# ----------------------------------------------------------- Aba Senhas ----
class AbaSenhas(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        self.qtd_var = tk.IntVar(value=5)
        self.tam_var = tk.IntVar(value=16)
        self.var_letras = tk.BooleanVar(value=True)
        self.var_digitos = tk.BooleanVar(value=True)
        self.var_simbolos = tk.BooleanVar(value=True)
        self.var_maiusculas = tk.BooleanVar(value=True)
        self.var_minusculas = tk.BooleanVar(value=True)
        self.var_ambiguos = tk.BooleanVar(value=False)
        self._pronto = False

        cfg = quadro_config(self)
        cfg.pack(fill="x", padx=10, pady=(10, 4))

        l1 = tk.Frame(cfg, bg=TEMA["painel"])
        l1.pack(fill="x", pady=3)
        rotulo(l1, "Quantidade:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        ttk.Spinbox(l1, from_=1, to=100, width=5,
                    textvariable=self.qtd_var).pack(side="left",
                                                    padx=(4, 20))
        rotulo(l1, "Tamanho:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.tam_label = tk.Label(l1, text="16", font=FONTE,
                                  bg=TEMA["painel"], fg=TEMA["texto"])
        self.slider = ttk.Scale(l1, from_=4, to=64,
                                variable=self.tam_var,
                                command=self._ao_mover_tamanho)
        self.slider.set(16)
        self.slider.pack(side="left", padx=6)
        self.tam_label.pack(side="left")

        l2 = tk.Frame(cfg, bg=TEMA["painel"])
        l2.pack(fill="x", pady=3)
        tk.Checkbutton(l2, text="Letras (A-Z, a-z)",
                       variable=self.var_letras, font=FONTE,
                       bg=TEMA["painel"], fg=TEMA["texto"]).pack(
                          side="left")
        tk.Checkbutton(l2, text="Números (0-9)",
                       variable=self.var_digitos, font=FONTE,
                       bg=TEMA["painel"], fg=TEMA["texto"]).pack(
                          side="left", padx=(10, 0))
        tk.Checkbutton(l2, text="Símbolos (!@#$…)",
                       variable=self.var_simbolos, font=FONTE,
                       bg=TEMA["painel"], fg=TEMA["texto"]).pack(
                          side="left", padx=(10, 0))

        l3 = tk.Frame(cfg, bg=TEMA["painel"])
        l3.pack(fill="x", pady=3)
        rotulo(l3, "Letras:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        tk.Checkbutton(l3, text="Maiúsculas",
                       variable=self.var_maiusculas, font=FONTE,
                       bg=TEMA["painel"], fg=TEMA["texto"]).pack(
                          side="left", padx=(4, 8))
        tk.Checkbutton(l3, text="Minúsculas",
                       variable=self.var_minusculas, font=FONTE,
                       bg=TEMA["painel"], fg=TEMA["texto"]).pack(
                          side="left", padx=4)
        tk.Checkbutton(l3, text="Excluir parecidos (l, 1, I, O, 0…)",
                       variable=self.var_ambiguos, font=FONTE,
                       bg=TEMA["painel"], fg=TEMA["texto"]).pack(
                          side="left", padx=(16, 0))

        l4 = tk.Frame(cfg, bg=TEMA["painel"])
        l4.pack(fill="x", pady=3)
        rotulo(l4, "Excluir caracteres:",
               fundo_painel=TEMA["painel"]).pack(side="left")
        self.entry_excluir = tk.Entry(l4, width=15, font=FONTE,
                                      bg=TEMA["campo"], fg=TEMA["texto"],
                                      insertbackground=TEMA["texto"])
        self.entry_excluir.pack(side="left", padx=6)
        rotulo(l4, "(opcional — não devem aparecer)", suave=True,
               font=("Segoe UI", 8), fundo_painel=TEMA["painel"]).pack(
                  side="left")

        botao(self, "⚡ Gerar senhas", self.gerar,
              "acento").pack(pady=6)

        forca = tk.Frame(self, bg=TEMA["fundo"])
        forca.pack(fill="x", padx=10)
        self.label_forca = tk.Label(forca, text="Entropia: —", font=FONTE,
                                    bg=TEMA["fundo"],
                                    fg=TEMA["texto_suave"])
        self.label_forca.pack(anchor="w")
        self.barra_forca = ttk.Progressbar(forca, maximum=128)
        self.barra_forca.pack(fill="x", pady=(2, 6))

        self.resultados = PainelResultados(self, ["senha"],
                                           larguras=[560], altura=9)
        self.resultados.pack(fill="both", expand=True, padx=10, pady=4)

        self._pronto = True
        self.atualizar_forca()

    def _ao_mover_tamanho(self, _v=None):
        self.tam_var.set(int(self.tam_var.get()))
        self.tam_label.config(text=str(self.tam_var.get()))
        self.atualizar_forca()

    def _parametros(self):
        return dict(tamanho=int(self.tam_var.get()),
                    usar_letras=self.var_letras.get(),
                    usar_digitos=self.var_digitos.get(),
                    usar_simbolos=self.var_simbolos.get(),
                    maiusculas=self.var_maiusculas.get(),
                    minusculas=self.var_minusculas.get(),
                    excluir_ambiguos=self.var_ambiguos.get(),
                    excluir_custom=self.entry_excluir.get())

    def atualizar_forca(self):
        if not self._pronto:
            return
        p = self._parametros()
        if not (p["usar_letras"] or p["usar_digitos"] or p["usar_simbolos"]):
            self.label_forca.config(
                text="Selecione pelo menos um tipo de caractere.",
                fg="#d9534f")
            self.barra_forca["value"] = 0
            return
        bits = entropia_bits(**p)
        texto, cor = classificar_forca(bits)
        self.label_forca.config(
            text=f"Entropia: {bits:.0f} bits por senha — {texto}", fg=cor)
        self.barra_forca["value"] = min(bits, 128)

    def gerar(self):
        try:
            p = self._parametros()
            if p["usar_letras"] and not (p["maiusculas"] or p["minusculas"]):
                messagebox.showwarning("Aviso", "Selecione maiúsculas e/ou "
                                                "minúsculas para usar letras.")
                return
            senhas = [gerar_senha(**p)
                      for _ in range(self.qtd_var.get())]
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return
        self.resultados.definir([(s,) for s in senhas])
        self.atualizar_forca()


# ---------------------------------------------------------- Aba Cartões ----
class AbaCartoes(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        cfg = quadro_config(self)
        cfg.pack(fill="x", padx=10, pady=(10, 4))

        l1 = tk.Frame(cfg, bg=TEMA["painel"])
        l1.pack(fill="x", pady=3)
        rotulo(l1, "Quantidade:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.qtd = tk.IntVar(value=5)
        ttk.Spinbox(l1, from_=1, to=100, width=5,
                    textvariable=self.qtd).pack(side="left", padx=(4, 16))
        rotulo(l1, "Bandeira:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.marca = tk.StringVar(value="aleatoria")
        ttk.Combobox(l1, textvariable=self.marca, state="readonly",
                     width=16,
                     values=["aleatoria"] + list(MARCAS_CARTAO)
                     ).pack(side="left", padx=4)
        self.formatar = tk.BooleanVar(value=True)
        tk.Checkbutton(l1, text="Formatado (grupos de 4)",
                       variable=self.formatar, font=FONTE,
                       bg=TEMA["painel"], fg=TEMA["texto"]).pack(
                          side="left", padx=12)

        botao(self, "💳 Gerar cartões de teste", self.gerar,
              "acento").pack(pady=6)

        self.resultados = PainelResultados(
            self, ["marca", "numero", "validade", "cvv", "titular"],
            larguras=[110, 190, 75, 55, 170])
        self.resultados.pack(fill="both", expand=True, padx=10, pady=4)

        val = quadro_config(self, " Validar número (algoritmo de Luhn) ")
        val.pack(fill="x", padx=10, pady=(4, 10))
        rotulo(val, "Número:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.entry_num = tk.Entry(val, width=24, font=FONTE,
                                  bg=TEMA["campo"], fg=TEMA["texto"],
                                  insertbackground=TEMA["texto"])
        self.entry_num.pack(side="left", padx=6)
        botao(val, "✔ Validar", self.validar).pack(side="left")
        self.label_val = tk.Label(val, text="", font=FONTE,
                                  bg=TEMA["painel"], fg=TEMA["texto"])
        self.label_val.pack(side="left", padx=10)

    def gerar(self):
        cartoes = gerar_cartoes(self.qtd.get(), self.marca.get(),
                                self.formatar.get())
        self.resultados.definir(
            [(c["marca"], c["numero"], c["validade"], c["cvv"],
              c["titular"]) for c in cartoes])

    def validar(self):
        d = "".join(c for c in self.entry_num.get() if c.isdigit())
        if not d:
            self.label_val.config(text="Digite um número.", fg="#d9534f")
            return
        if validar_luhn(d):
            self.label_val.config(
                text=f"✔ Válido — bandeira: {identificar_bandeira(d)}",
                fg="#27ae60")
        else:
            self.label_val.config(text="✘ Inválido (falhou no Luhn)",
                                  fg="#d9534f")


# -------------------------------------------------------- Aba CPF & CNPJ ----
class AbaDocumentos(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        cfg = quadro_config(self)
        cfg.pack(fill="x", padx=10, pady=(10, 4))

        l1 = tk.Frame(cfg, bg=TEMA["painel"])
        l1.pack(fill="x", pady=3)
        rotulo(l1, "Quantidade:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.qtd = tk.IntVar(value=10)
        ttk.Spinbox(l1, from_=1, to=500, width=5,
                    textvariable=self.qtd).pack(side="left", padx=(4, 16))
        self.mascarado = tk.BooleanVar(value=True)
        tk.Checkbutton(l1, text="Mascarado (000.000.000-00)",
                       variable=self.mascarado, font=FONTE,
                       bg=TEMA["painel"], fg=TEMA["texto"]).pack(
                          side="left")

        botoes = tk.Frame(self, bg=TEMA["fundo"])
        botoes.pack(pady=6)
        botao(botoes, "🆔 Gerar CPFs", self.gerar_cpfs).pack(side="left",
                                                             padx=4)
        botao(botoes, "🏢 Gerar CNPJs", self.gerar_cnpjs).pack(side="left",
                                                               padx=4)

        self.resultados = PainelResultados(self, ["tipo", "numero"],
                                           larguras=[70, 200], altura=9)
        self.resultados.pack(fill="both", expand=True, padx=10, pady=4)

        val = quadro_config(self, " Validar documento existente ")
        val.pack(fill="x", padx=10, pady=(4, 10))
        rotulo(val, "Número:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.entry_doc = tk.Entry(val, width=24, font=FONTE,
                                  bg=TEMA["campo"], fg=TEMA["texto"],
                                  insertbackground=TEMA["texto"])
        self.entry_doc.pack(side="left", padx=6)
        botao(val, "✔ Validar CPF",
              lambda: self.validar_doc("CPF")).pack(side="left",
                                                    padx=(0, 4))
        botao(val, "✔ Validar CNPJ",
              lambda: self.validar_doc("CNPJ")).pack(side="left")
        self.label_val = tk.Label(val, text="", font=FONTE,
                                  bg=TEMA["painel"], fg=TEMA["texto"])
        self.label_val.pack(side="left", padx=10)

    def gerar_cpfs(self):
        linhas = [("CPF", gerar_cpf(self.mascarado.get()))
                  for _ in range(self.qtd.get())]
        self.resultados.definir(linhas)

    def gerar_cnpjs(self):
        linhas = [("CNPJ", gerar_cnpj(self.mascarado.get()))
                  for _ in range(self.qtd.get())]
        self.resultados.definir(linhas)

    def validar_doc(self, tipo):
        doc = self.entry_doc.get().strip()
        if not doc:
            self.label_val.config(text="Digite um número.", fg="#d9534f")
            return
        ok = validar_cpf(doc) if tipo == "CPF" else validar_cnpj(doc)
        if ok:
            self.label_val.config(text=f"✔ {tipo} válido", fg="#27ae60")
        else:
            self.label_val.config(text=f"✘ {tipo} inválido", fg="#d9534f")


# --------------------------------------------------------- Aba Dados fake ----
class AbaFake(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        cfg = quadro_config(self)
        cfg.pack(fill="x", padx=10, pady=(10, 4))
        l1 = tk.Frame(cfg, bg=TEMA["painel"])
        l1.pack(fill="x", pady=3)
        rotulo(l1, "Quantidade de pessoas:",
               fundo_painel=TEMA["painel"]).pack(side="left")
        self.qtd = tk.IntVar(value=10)
        ttk.Spinbox(l1, from_=1, to=500, width=5,
                    textvariable=self.qtd).pack(side="left", padx=4)
        botao(self, "👤 Gerar pessoas fictícias", self.gerar,
              "acento").pack(pady=6)

        self.resultados = PainelResultados(
            self, ["nome", "email", "telefone", "cidade", "nascimento",
                   "empresa"],
            larguras=[150, 180, 125, 110, 90, 160])
        self.resultados.pack(fill="both", expand=True, padx=10, pady=4)

    def gerar(self):
        pessoas = [gerar_pessoa() for _ in range(self.qtd.get())]
        self.resultados.definir(
            [(p["nome"], p["email"], p["telefone"], p["cidade"],
              p["nascimento"], p["empresa"]) for p in pessoas])


# ------------------------------------------------------------- Aba UUID ----
class AbaUuid(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        cfg = quadro_config(self)
        cfg.pack(fill="x", padx=10, pady=(10, 4))
        l1 = tk.Frame(cfg, bg=TEMA["painel"])
        l1.pack(fill="x", pady=3)
        rotulo(l1, "Quantidade:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.qtd = tk.IntVar(value=10)
        ttk.Spinbox(l1, from_=1, to=500, width=5,
                    textvariable=self.qtd).pack(side="left", padx=(4, 16))
        self.maiusculas = tk.BooleanVar(value=False)
        tk.Checkbutton(l1, text="MAIÚSCULAS", variable=self.maiusculas,
                       font=FONTE, bg=TEMA["painel"],
                       fg=TEMA["texto"]).pack(side="left")
        botao(self, "🧬 Gerar UUIDs (v4)", self.gerar,
              "acento").pack(pady=6)

        self.resultados = PainelResultados(self, ["uuid", "sem_hifens"],
                                           larguras=[300, 280], altura=10)
        self.resultados.pack(fill="both", expand=True, padx=10, pady=4)

    def gerar(self):
        pares = gerar_uuids(self.qtd.get(), self.maiusculas.get())
        self.resultados.definir(pares)


# ------------------------------------------------------------ Aba Lorem ----
class AbaLorem(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        cfg = quadro_config(self)
        cfg.pack(fill="x", padx=10, pady=(10, 4))
        l1 = tk.Frame(cfg, bg=TEMA["painel"])
        l1.pack(fill="x", pady=3)
        rotulo(l1, "Parágrafos:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.paragrafos = tk.IntVar(value=3)
        ttk.Spinbox(l1, from_=1, to=20, width=4,
                    textvariable=self.paragrafos).pack(side="left",
                                                       padx=(4, 16))
        rotulo(l1, "Frases por parágrafo:",
               fundo_painel=TEMA["painel"]).pack(side="left")
        self.frases = tk.IntVar(value=4)
        ttk.Spinbox(l1, from_=1, to=10, width=4,
                    textvariable=self.frases).pack(side="left", padx=4)
        botao(self, "📄 Gerar texto", self.gerar,
              "acento").pack(pady=6)

        self.resultados = PainelResultados(self, ["n", "paragrafo"],
                                           larguras=[36, 620], altura=10)
        self.resultados.pack(fill="both", expand=True, padx=10, pady=4)

    def gerar(self):
        textos = gerar_lorem(self.paragrafos.get(), self.frases.get())
        self.resultados.definir(
            [(i + 1, t) for i, t in enumerate(textos)])


# ------------------------------------------------------------ Aba Hashes ----
class AbaHashes(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        cfg = quadro_config(self, " Texto de entrada ")
        cfg.pack(fill="x", padx=10, pady=(10, 4))
        self.entrada = tk.Text(cfg, height=4, font=("Consolas", 10),
                               wrap="word", bg=TEMA["campo"],
                               fg=TEMA["texto"],
                               insertbackground=TEMA["texto"])
        self.entrada.pack(fill="x")
        botao(self, "🔒 Gerar hashes", self.gerar,
              "acento").pack(pady=6)

        self.resultados = PainelResultados(self, ["algoritmo", "hash"],
                                           larguras=[90, 540], altura=4)
        self.resultados.pack(fill="both", expand=True, padx=10, pady=4)

    def gerar(self):
        texto = self.entrada.get("1.0", "end-1c")
        try:
            pares = gerar_hashes(texto)
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return
        self.resultados.definir(pares)


# ----------------------------------------------------------- Aba Base64 ----
class AbaBase64(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        cfg = quadro_config(self, " Texto ")
        cfg.pack(fill="x", padx=10, pady=(10, 4))
        self.entrada = tk.Text(cfg, height=4, font=("Consolas", 10),
                               wrap="word", bg=TEMA["campo"],
                               fg=TEMA["texto"],
                               insertbackground=TEMA["texto"])
        self.entrada.pack(fill="x")

        botoes = tk.Frame(self, bg=TEMA["fundo"])
        botoes.pack(pady=6)
        botao(botoes, "➡ Codificar", self.codificar,
              "acento").pack(side="left", padx=4)
        botao(botoes, "⬅ Decodificar", self.decodificar,
              "acento").pack(side="left", padx=4)
        botao(botoes, "📋 Copiar resultado", self.copiar).pack(side="left",
                                                              padx=4)

        saida_cfg = quadro_config(self, " Resultado ")
        saida_cfg.pack(fill="both", expand=True, padx=10, pady=4)
        self.saida = tk.Text(saida_cfg, height=5, font=("Consolas", 10),
                             wrap="word", state="disabled",
                             bg=TEMA["campo"], fg=TEMA["texto"],
                             insertbackground=TEMA["texto"])
        self.saida.pack(fill="both", expand=True)

    def _definir_saida(self, texto):
        self.saida.config(state="normal")
        self.saida.delete("1.0", "end")
        self.saida.insert("1.0", texto)
        self.saida.config(state="disabled")

    def codificar(self):
        texto = self.entrada.get("1.0", "end-1c")
        if not texto:
            messagebox.showwarning("Aviso", "Digite ou cole um texto.")
            return
        self._definir_saida(base64_codificar(texto))

    def decodificar(self):
        texto = self.entrada.get("1.0", "end-1c")
        if not texto:
            messagebox.showwarning("Aviso", "Digite ou cole um Base64.")
            return
        try:
            self._definir_saida(base64_decodificar(texto))
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))

    def copiar(self):
        texto = self.saida.get("1.0", "end-1c")
        if not texto:
            messagebox.showinfo("Aviso", "Nada para copiar ainda.")
            return
        self.clipboard_clear()
        self.clipboard_append(texto)
        messagebox.showinfo("Copiado!", "Resultado copiado.")


# ------------------------------------------------------- Aba Timestamp ----
class AbaTimestamp(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        cfg1 = quadro_config(self, " Unix → data/hora ")
        cfg1.pack(fill="x", padx=10, pady=(10, 2))
        l1 = tk.Frame(cfg1, bg=TEMA["painel"])
        l1.pack(fill="x", pady=2)
        rotulo(l1, "Timestamp (segundos):",
               fundo_painel=TEMA["painel"]).pack(side="left")
        self.entry_ts = tk.Entry(l1, width=16, font=FONTE,
                                 bg=TEMA["campo"], fg=TEMA["texto"],
                                 insertbackground=TEMA["texto"])
        self.entry_ts.pack(side="left", padx=6)
        botao(l1, "➡ Converter", self.de_unix,
              "acento").pack(side="left", padx=4)
        botao(l1, "⏰ Agora", self.agora).pack(side="left", padx=4)

        cfg2 = quadro_config(self, " Data/hora → Unix ")
        cfg2.pack(fill="x", padx=10, pady=2)
        l2 = tk.Frame(cfg2, bg=TEMA["painel"])
        l2.pack(fill="x", pady=2)
        rotulo(l2, "Data e/ou hora:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.entry_data = tk.Entry(l2, width=22, font=FONTE,
                                   bg=TEMA["campo"], fg=TEMA["texto"],
                                   insertbackground=TEMA["texto"])
        self.entry_data.pack(side="left", padx=6)
        botao(l2, "➡ Converter", self.para_unix,
              "acento").pack(side="left", padx=4)
        rotulo(l2, "Formatos: 15/12/2026 · 15/12/2026 14:30 · "
                   "2026-12-15 · 2026-12-15 14:30:00",
               suave=True, font=("Segoe UI", 8),
               fundo_painel=TEMA["painel"]).pack(side="left", padx=8)

        self.resultados = PainelResultados(self, ["formato", "valor"],
                                           larguras=[170, 320], altura=4)
        self.resultados.pack(fill="both", expand=True, padx=10, pady=4)

    def de_unix(self):
        texto = self.entry_ts.get().strip().replace(".", "")
        if not texto.lstrip("-").isdigit():
            messagebox.showerror("Erro", "Digite um número inteiro de "
                                         "segundos.")
            return
        r = unix_para_data(int(texto))
        self.resultados.definir([
            ("Unix (segundos)", r["unix"]),
            ("Legível (UTC)", r["legivel_utc"]),
            ("Legível (Brasília, UTC−3)", r["legivel_brt"]),
            ("ISO 8601", r["iso"]),
        ])

    def agora(self):
        agora = int(datetime.now(timezone.utc).timestamp())
        self.entry_ts.delete(0, "end")
        self.entry_ts.insert(0, str(agora))
        self.de_unix()

    def para_unix(self):
        try:
            ts = data_para_unix(self.entry_data.get())
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return
        r = unix_para_data(ts)
        self.resultados.definir([
            ("Unix (segundos)", r["unix"]),
            ("Legível (UTC)", r["legivel_utc"]),
            ("Legível (Brasília, UTC−3)", r["legivel_brt"]),
            ("ISO 8601", r["iso"]),
        ])


# ------------------------------------------------------------- Aba Cores ----
class AbaCores(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg=TEMA["fundo"])
        cfg = quadro_config(self)
        cfg.pack(fill="x", padx=10, pady=(10, 4))
        l1 = tk.Frame(cfg, bg=TEMA["painel"])
        l1.pack(fill="x", pady=3)
        rotulo(l1, "Quantidade:", fundo_painel=TEMA["painel"]).pack(
            side="left")
        self.qtd = tk.IntVar(value=10)
        ttk.Spinbox(l1, from_=1, to=100, width=5,
                    textvariable=self.qtd).pack(side="left", padx=(4, 16))
        botao(l1, "🎨 Gerar", self.gerar, "acento").pack(side="left")
        botao(self, "🎨 Gerar paleta de cores", self.gerar,
              "acento").pack(pady=6)

        self.resultados = PainelResultados(self, ["hex", "rgb"],
                                           larguras=[120, 150], altura=10)
        self.resultados.pack(fill="both", expand=True, padx=10, pady=4)

    def gerar(self):
        cores = gerar_cores(self.qtd.get())
        tags = []
        for i, (hexc, _rgb) in enumerate(cores):
            tag = f"cor{i}"
            # texto preto ou branco conforme o brilho do fundo
            r = int(hexc[1:3], 16)
            g = int(hexc[3:5], 16)
            b = int(hexc[5:7], 16)
            brilho = 0.299 * r + 0.587 * g + 0.114 * b
            fg = "#000000" if brilho > 150 else "#ffffff"
            self.resultados.lista.tag_configure(tag, background=hexc,
                                                foreground=fg)
            tags.append(tag)
        self.resultados.definir(cores, tags=tags)


# --------------------------------------------------------- Janela principal
class DevToolkitApp(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("CaniveteDevico — Gerador de dados para desenvolvedores")
        self.geometry("780x720")
        self.minsize(700, 640)
        self.configure(bg=TEMA["fundo"])

        self._logo_img, _ = carregar_logo_tk()
        if self._logo_img is not None:
            # ícone da janela (e de janelas futuras do processo)
            self.iconphoto(True, self._logo_img)

        configurar_estilos_ttk(self)

        # --- cabeçalho: logo + título + alternador de tema ---
        cab = tk.Frame(self, bg=TEMA["fundo"])
        cab.pack(fill="x", padx=12, pady=(8, 0))

        if self._logo_img is not None:
            self._logo_cab = self._logo_img.subsample(2, 2)  # 64→32px
            tk.Label(cab, image=self._logo_cab,
                     bg=TEMA["fundo"]).pack(side="left", padx=(0, 8))

        self.label_titulo = tk.Label(
            cab, text="CaniveteDevico", font=("Segoe UI", 15, "bold"),
            bg=TEMA["fundo"], fg=TEMA["titulo"])
        self.label_titulo.pack(side="left")

        self.botao_tema = tk.Button(
            cab, text="☀️  Tema claro", command=self.alternar_tema,
            bg=TEMA["campo"], fg=TEMA["texto"], font=FONTE,
            activebackground=TEMA["campo_ativo"],
            activeforeground=TEMA["texto"], cursor="hand2",
            relief="flat", padx=10)
        self.botao_tema.pack(side="right")
        _BOTOES.append((self.botao_tema, "_tema"))

        # --- abas ---
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=6)

        abas = [
            ("🔐 Senhas", AbaSenhas),
            ("💳 Cartões", AbaCartoes),
            ("🆔 CPF & CNPJ", AbaDocumentos),
            ("👤 Dados fake", AbaFake),
            ("🧬 UUID", AbaUuid),
            ("📄 Lorem Ipsum", AbaLorem),
            ("🔒 Hashes", AbaHashes),
            ("🔤 Base64", AbaBase64),
            ("🕐 Timestamp", AbaTimestamp),
            ("🎨 Cores", AbaCores),
        ]
        self.abas = {}
        for titulo, classe in abas:
            aba = classe(self.notebook)
            self.notebook.add(aba, text=titulo)
            self.abas[classe.__name__] = aba

        self._rodape = tk.Label(
            self, text="⚠️ Todos os dados gerados são FICTÍCIOS, apenas "
                       "para testes de software — 100% offline.",
            bg=TEMA["fundo"], fg=TEMA["texto_suave"],
            font=("Segoe UI", 8))
        self._rodape.pack(side="bottom", fill="x", pady=3)

        self._tema_escuro = True

        # Repinta a interface já com o tema escuro. Sem isso, as
        # checkboxes nascem com o indicador na cor padrão do sistema
        # (clara) e parecem desmarcadas até a primeira troca de tema.
        repintar(self)

    # ---------------- alternância de tema ----------------

    def alternar_tema(self):
        """Troca entre escuro ↔ claro e repinta toda a interface."""
        self._tema_escuro = not self._tema_escuro
        novo = TEMAS["escuro"] if self._tema_escuro else TEMAS["claro"]
        TEMA.clear()
        TEMA.update(novo)

        self.configure(bg=TEMA["fundo"])
        configurar_estilos_ttk(self)
        repintar(self)

        self.label_titulo.config(fg=TEMA["titulo"])
        self.botao_tema.config(
            text="🌙  Tema escuro" if self._tema_escuro
            else "☀️  Tema claro")
        for b, papel in _BOTOES:
            try:
                if papel == "_tema":
                    b.config(bg=TEMA["campo"],
                             activebackground=TEMA["campo_ativo"],
                             fg=TEMA["texto"],
                             activeforeground=TEMA["texto"])
                else:
                    b.config(bg=TEMA[papel],
                             activebackground=TEMA[papel + "_ativo"])
            except tk.TclError:
                pass  # botão já destruído


if __name__ == "__main__":
    app = DevToolkitApp()
    app.mainloop()
