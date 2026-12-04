"""
Módulo de Matrículas: liga um aluno a um plano.

Regras de negócio:
- Só é possível matricular aluno e plano que estejam cadastrados.
- Cada aluno pode ter apenas UMA matrícula ativa por vez.
- Desconto por fidelidade: 5% no plano de 6 meses e 10% no de 12 meses.
- O valor total é calculado e guardado no momento da matrícula,
  então mudanças futuras no preço do plano não afetam o contrato.
- Cancelar não apaga a matrícula: o status muda para "cancelada"
  e ela continua no histórico.
"""

import dados
from utils import cabecalho, linha, pausar, ler_inteiro, confirmar, formatar_moeda
from alunos import buscar_aluno_por_id, selecionar_aluno, listar_alunos
from planos import buscar_plano_por_id, selecionar_plano, listar_planos

# Percentual de desconto de acordo com a duração do plano (em meses)
DESCONTOS = {1: 0.0, 3: 0.0, 6: 0.05, 12: 0.10}


# ---------------------------------------------------------------
# Funções auxiliares (também usadas pelos relatórios)
# ---------------------------------------------------------------

def calcular_valores(plano):
    """Retorna (valor_bruto, valor_desconto, valor_total) de um plano."""
    valor_bruto = plano["valor_mensal"] * plano["duracao_meses"]
    percentual = DESCONTOS.get(plano["duracao_meses"], 0.0)
    valor_desconto = valor_bruto * percentual
    valor_total = valor_bruto - valor_desconto
    return valor_bruto, valor_desconto, valor_total


def buscar_matricula_por_id(id_matricula):
    for matricula in dados.matriculas:
        if matricula["id"] == id_matricula:
            return matricula
    return None


def buscar_matricula_ativa(id_aluno):
    """Retorna a matrícula ativa do aluno, ou None se ele não tiver."""
    for matricula in dados.matriculas:
        if matricula["id_aluno"] == id_aluno and matricula["status"] == "ativa":
            return matricula
    return None


def exibir_matricula(matricula):
    """Mostra uma matrícula em uma linha, com nome do aluno e do plano."""
    aluno = buscar_aluno_por_id(matricula["id_aluno"])
    plano = buscar_plano_por_id(matricula["id_plano"])
    nome_aluno = aluno["nome"] if aluno else "(aluno excluído)"
    nome_plano = plano["nome"] if plano else "(plano excluído)"
    print(f"[{matricula['id']}] {nome_aluno} | Plano: {nome_plano} | "
          f"Total: {formatar_moeda(matricula['valor_total'])} | "
          f"Status: {matricula['status'].upper()}")


def mostrar_resumo_valores(plano):
    valor_bruto, valor_desconto, valor_total = calcular_valores(plano)
    print(f"\nPlano: {plano['nome']} ({plano['duracao_meses']} mês(es))")
    print(f"Valor sem desconto: {formatar_moeda(valor_bruto)}")
    print(f"Desconto:           {formatar_moeda(valor_desconto)}")
    print(f"Valor total:        {formatar_moeda(valor_total)}")
    return valor_total


# ---------------------------------------------------------------
# Operações
# ---------------------------------------------------------------

def nova_matricula():
    cabecalho("NOVA MATRÍCULA")
    if not dados.alunos:
        print("Cadastre um aluno antes de fazer matrículas.")
        return
    if not dados.planos:
        print("Cadastre um plano antes de fazer matrículas.")
        return

    listar_alunos()
    aluno = selecionar_aluno()
    if aluno is None:
        return

    # Regra de negócio: só uma matrícula ativa por aluno
    if buscar_matricula_ativa(aluno["id"]) is not None:
        print("Este aluno já possui uma matrícula ativa.")
        print("Use a opção 'Trocar plano' ou cancele a matrícula atual.")
        return

    listar_planos()
    plano = selecionar_plano()
    if plano is None:
        return

    valor_total = mostrar_resumo_valores(plano)
    if not confirmar("\nConfirmar matrícula?"):
        print("Matrícula cancelada pelo usuário.")
        return

    matricula = {
        "id": dados.gerar_id("matriculas"),
        "id_aluno": aluno["id"],
        "id_plano": plano["id"],
        "valor_total": valor_total,
        "status": "ativa",
    }
    dados.matriculas.append(matricula)
    print(f"\nMatrícula realizada com sucesso! ID: {matricula['id']}")


def listar_matriculas():
    cabecalho("LISTA DE MATRÍCULAS")
    if not dados.matriculas:
        print("Nenhuma matrícula registrada.")
        return
    for matricula in dados.matriculas:
        exibir_matricula(matricula)
    linha()
    ativas = sum(1 for m in dados.matriculas if m["status"] == "ativa")
    print(f"Total: {len(dados.matriculas)} | Ativas: {ativas}")


def consultar_matricula_do_aluno():
    cabecalho("MATRÍCULAS DO ALUNO")
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
        return
    aluno = selecionar_aluno()
    if aluno is None:
        return
    historico = [m for m in dados.matriculas if m["id_aluno"] == aluno["id"]]
    if not historico:
        print(f"{aluno['nome']} nunca foi matriculado(a).")
        return
    print(f"\nHistórico de {aluno['nome']}:")
    for matricula in historico:
        exibir_matricula(matricula)


def trocar_plano():
    cabecalho("TROCAR PLANO")
    if not dados.matriculas:
        print("Nenhuma matrícula registrada.")
        return
    aluno = selecionar_aluno()
    if aluno is None:
        return
    matricula = buscar_matricula_ativa(aluno["id"])
    if matricula is None:
        print("Este aluno não possui matrícula ativa.")
        return

    exibir_matricula(matricula)
    listar_planos()
    novo_plano = selecionar_plano()
    if novo_plano is None:
        return
    if novo_plano["id"] == matricula["id_plano"]:
        print("O aluno já está neste plano.")
        return

    novo_total = mostrar_resumo_valores(novo_plano)
    if confirmar("\nConfirmar troca de plano?"):
        matricula["id_plano"] = novo_plano["id"]
        matricula["valor_total"] = novo_total
        print("Plano trocado com sucesso!")
    else:
        print("Troca cancelada.")


def cancelar_matricula():
    cabecalho("CANCELAR MATRÍCULA")
    if not dados.matriculas:
        print("Nenhuma matrícula registrada.")
        return
    id_matricula = ler_inteiro("Informe o ID da matrícula: ", minimo=1)
    matricula = buscar_matricula_por_id(id_matricula)
    if matricula is None:
        print("Matrícula não encontrada.")
        return
    if matricula["status"] != "ativa":
        print("Esta matrícula já está cancelada.")
        return

    exibir_matricula(matricula)
    if confirmar("Confirma o cancelamento?"):
        matricula["status"] = "cancelada"
        print("Matrícula cancelada. Ela continua no histórico.")
    else:
        print("Operação desfeita.")


# ---------------------------------------------------------------
# Menu do módulo
# ---------------------------------------------------------------

def menu_matriculas():
    while True:
        cabecalho("MATRÍCULAS")
        print("1 - Nova matrícula")
        print("2 - Listar matrículas")
        print("3 - Consultar matrículas de um aluno")
        print("4 - Trocar plano")
        print("5 - Cancelar matrícula")
        print("0 - Voltar ao menu principal")
        linha()
        opcao = ler_inteiro("Digite a opção desejada: ", 0, 5)

        if opcao == 0:
            break
        elif opcao == 1:
            nova_matricula()
        elif opcao == 2:
            listar_matriculas()
        elif opcao == 3:
            consultar_matricula_do_aluno()
        elif opcao == 4:
            trocar_plano()
        elif opcao == 5:
            cancelar_matricula()
        pausar()
