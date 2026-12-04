"""
Módulo de Planos: cadastro, consulta, alteração e exclusão (CRUD).

Regras de negócio:
- O nome do plano é obrigatório e não pode se repetir
  (sem diferenciar maiúsculas de minúsculas).
- O valor mensal deve ser de pelo menos R$ 1,00.
- A duração só pode ser de 1, 3, 6 ou 12 meses.
- Plano usado em matrícula ativa não pode ser excluído.
- Mudar o valor de um plano não altera matrículas já feitas,
  porque cada matrícula guarda o valor do momento da contratação.
"""

import dados
from utils import (cabecalho, linha, pausar, ler_texto, ler_inteiro,
                   ler_decimal, confirmar, formatar_moeda)

DURACOES_PERMITIDAS = (1, 3, 6, 12)
VALOR_MINIMO = 1.00


# ---------------------------------------------------------------
# Funções auxiliares (também usadas por outros módulos)
# ---------------------------------------------------------------

def buscar_plano_por_id(id_plano):
    """Retorna o plano com o id informado, ou None se não existir."""
    for plano in dados.planos:
        if plano["id"] == id_plano:
            return plano
    return None


def nome_ja_existe(nome, id_ignorar=None):
    """Verifica se já existe outro plano com o mesmo nome."""
    for plano in dados.planos:
        if plano["nome"].lower() == nome.lower() and plano["id"] != id_ignorar:
            return True
    return False


def contar_matriculas_ativas(id_plano):
    """Conta quantas matrículas ativas usam o plano."""
    total = 0
    for matricula in dados.matriculas:
        if matricula["id_plano"] == id_plano and matricula["status"] == "ativa":
            total += 1
    return total


def ler_duracao():
    """Lê a duração e só aceita os valores permitidos."""
    opcoes = ", ".join(str(d) for d in DURACOES_PERMITIDAS)
    while True:
        duracao = ler_inteiro(f"Duração em meses ({opcoes}): ")
        if duracao in DURACOES_PERMITIDAS:
            return duracao
        print(f"Duração inválida. Escolha entre: {opcoes}.")


def exibir_plano(plano):
    """Mostra os dados de um plano em uma linha."""
    ativas = contar_matriculas_ativas(plano["id"])
    print(f"[{plano['id']}] {plano['nome']} | {formatar_moeda(plano['valor_mensal'])}/mês | "
          f"{plano['duracao_meses']} mês(es) | Matrículas ativas: {ativas}")


def selecionar_plano():
    """Pede o id de um plano e o retorna. Retorna None se não existir."""
    id_plano = ler_inteiro("Informe o ID do plano: ", minimo=1)
    plano = buscar_plano_por_id(id_plano)
    if plano is None:
        print("Plano não encontrado.")
    return plano


# ---------------------------------------------------------------
# Operações do CRUD
# ---------------------------------------------------------------

def cadastrar_plano():
    cabecalho("CADASTRAR PLANO")

    while True:
        nome = ler_texto("Nome do plano: ").title()
        if not nome_ja_existe(nome):
            break
        print("Já existe um plano com este nome.")

    valor_mensal = ler_decimal("Valor mensal (R$): ", minimo=VALOR_MINIMO)
    duracao = ler_duracao()

    plano = {
        "id": dados.gerar_id("planos"),
        "nome": nome,
        "valor_mensal": valor_mensal,
        "duracao_meses": duracao,
    }
    dados.planos.append(plano)
    print(f"\nPlano cadastrado com sucesso! ID: {plano['id']}")


def listar_planos():
    cabecalho("LISTA DE PLANOS")
    if not dados.planos:
        print("Nenhum plano cadastrado.")
        return
    for plano in dados.planos:
        exibir_plano(plano)
    linha()
    print(f"Total: {len(dados.planos)} plano(s)")


def consultar_plano():
    cabecalho("CONSULTAR PLANO")
    if not dados.planos:
        print("Nenhum plano cadastrado.")
        return
    plano = selecionar_plano()
    if plano is None:
        return
    total_contrato = plano["valor_mensal"] * plano["duracao_meses"]
    print(f"\nNome: {plano['nome']}")
    print(f"Valor mensal: {formatar_moeda(plano['valor_mensal'])}")
    print(f"Duração: {plano['duracao_meses']} mês(es)")
    print(f"Valor total sem desconto: {formatar_moeda(total_contrato)}")
    print(f"Matrículas ativas: {contar_matriculas_ativas(plano['id'])}")


def alterar_plano():
    cabecalho("ALTERAR PLANO")
    if not dados.planos:
        print("Nenhum plano cadastrado.")
        return
    plano = selecionar_plano()
    if plano is None:
        return

    exibir_plano(plano)
    print("\nDeixe em branco e aperte ENTER para manter o valor atual.")

    while True:
        novo_nome = ler_texto(f"Nome [{plano['nome']}]: ", obrigatorio=False).title()
        if not novo_nome:
            break
        if not nome_ja_existe(novo_nome, id_ignorar=plano["id"]):
            plano["nome"] = novo_nome
            break
        print("Já existe um plano com este nome.")

    while True:
        entrada = ler_texto(f"Valor mensal [{formatar_moeda(plano['valor_mensal'])}]: ",
                            obrigatorio=False)
        if not entrada:
            break
        try:
            novo_valor = float(entrada.replace(",", "."))
        except ValueError:
            print("Digite um número válido (ex.: 99,90).")
            continue
        if novo_valor >= VALOR_MINIMO:
            plano["valor_mensal"] = novo_valor
            break
        print(f"O valor deve ser no mínimo {formatar_moeda(VALOR_MINIMO)}.")

    while True:
        entrada = ler_texto(f"Duração em meses [{plano['duracao_meses']}]: ",
                            obrigatorio=False)
        if not entrada:
            break
        if entrada.isdigit() and int(entrada) in DURACOES_PERMITIDAS:
            plano["duracao_meses"] = int(entrada)
            break
        print("Duração inválida. Escolha entre: 1, 3, 6, 12.")

    print("\nPlano alterado com sucesso!")
    if contar_matriculas_ativas(plano["id"]) > 0:
        print("Obs.: matrículas já feitas mantêm o valor contratado.")


def excluir_plano():
    cabecalho("EXCLUIR PLANO")
    if not dados.planos:
        print("Nenhum plano cadastrado.")
        return
    plano = selecionar_plano()
    if plano is None:
        return

    # Regra de negócio: não excluir plano em uso
    if contar_matriculas_ativas(plano["id"]) > 0:
        print("Não é possível excluir: existem matrículas ativas neste plano.")
        return

    exibir_plano(plano)
    if confirmar("Confirma a exclusão deste plano?"):
        dados.planos.remove(plano)
        print("Plano excluído com sucesso!")
    else:
        print("Exclusão cancelada.")


# ---------------------------------------------------------------
# Menu do módulo
# ---------------------------------------------------------------

def menu_planos():
    while True:
        cabecalho("GERENCIAR PLANOS")
        print("1 - Cadastrar plano")
        print("2 - Listar planos")
        print("3 - Consultar plano")
        print("4 - Alterar plano")
        print("5 - Excluir plano")
        print("0 - Voltar ao menu principal")
        linha()
        opcao = ler_inteiro("Digite a opção desejada: ", 0, 5)

        if opcao == 0:
            break
        elif opcao == 1:
            cadastrar_plano()
        elif opcao == 2:
            listar_planos()
        elif opcao == 3:
            consultar_plano()
        elif opcao == 4:
            alterar_plano()
        elif opcao == 5:
            excluir_plano()
        pausar()
