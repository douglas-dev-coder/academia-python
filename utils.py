"""
Funções auxiliares reutilizadas por todos os módulos:
exibição de cabeçalhos e leitura de dados com validação.
"""

LARGURA = 40


def linha():
    """Imprime uma linha separadora."""
    print("=" * LARGURA)


def cabecalho(titulo, subtitulo=None):
    """Imprime um título centralizado entre duas linhas."""
    print()
    linha()
    print(titulo.center(LARGURA))
    if subtitulo:
        print(subtitulo.center(LARGURA))
    linha()


def pausar():
    """Espera o usuário apertar ENTER antes de voltar ao menu."""
    input("\nPressione ENTER para continuar...")


def ler_texto(mensagem, obrigatorio=True):
    """Lê um texto. Se for obrigatório, não aceita valor vazio."""
    while True:
        valor = input(mensagem).strip()
        if valor or not obrigatorio:
            return valor
        print("Este campo é obrigatório.")


def ler_inteiro(mensagem, minimo=None, maximo=None):
    """Lê um número inteiro, repetindo até ser válido e estar no intervalo."""
    while True:
        entrada = input(mensagem).strip()
        try:
            valor = int(entrada)
        except ValueError:
            print("Digite um número inteiro válido.")
            continue

        if minimo is not None and valor < minimo:
            print(f"O valor deve ser no mínimo {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"O valor deve ser no máximo {maximo}.")
        else:
            return valor


def ler_decimal(mensagem, minimo=None):
    """Lê um número decimal. Aceita vírgula ou ponto (ex.: 99,90)."""
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
        except ValueError:
            print("Digite um número válido (ex.: 99,90).")
            continue

        if minimo is not None and valor < minimo:
            print(f"O valor deve ser no mínimo {formatar_moeda(minimo)}.")
        else:
            return valor


def confirmar(mensagem):
    """Pergunta sim/não. Retorna True somente se o usuário digitar 's'."""
    resposta = input(f"{mensagem} (s/n): ").strip().lower()
    return resposta == "s"


def formatar_moeda(valor):
    """Formata um número no padrão brasileiro: 1234.5 -> R$ 1.234,50"""
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"
