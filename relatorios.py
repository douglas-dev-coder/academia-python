"""
Módulo de Relatórios: resumos calculados a partir dos dados em memória.
Nenhum relatório altera os dados, apenas consulta.
"""

import dados
from utils import cabecalho, linha, pausar, ler_inteiro, formatar_moeda
from alunos import aluno_tem_matricula_ativa, exibir_aluno
from planos import contar_matriculas_ativas

FAIXAS_ETARIAS = [
    ("14 a 17 anos", 14, 17),
    ("18 a 29 anos", 18, 29),
    ("30 a 59 anos", 30, 59),
    ("60 anos ou mais", 60, 200),
]


def resumo_geral():
    cabecalho("RESUMO GERAL")
    ativas = [m for m in dados.matriculas if m["status"] == "ativa"]
    canceladas = [m for m in dados.matriculas if m["status"] == "cancelada"]
    receita = sum(m["valor_total"] for m in ativas)

    print(f"Alunos cadastrados:     {len(dados.alunos)}")
    print(f"Planos cadastrados:     {len(dados.planos)}")
    print(f"Matrículas ativas:      {len(ativas)}")
    print(f"Matrículas canceladas:  {len(canceladas)}")
    linha()
    print(f"Receita contratada (matrículas ativas): {formatar_moeda(receita)}")


def alunos_sem_matricula():
    cabecalho("ALUNOS SEM MATRÍCULA ATIVA")
    lista = [a for a in dados.alunos if not aluno_tem_matricula_ativa(a["id"])]
    if not lista:
        print("Todos os alunos estão matriculados.")
        return
    for aluno in lista:
        exibir_aluno(aluno)
    linha()
    print(f"Total: {len(lista)} aluno(s) para a equipe entrar em contato.")


def matriculas_por_plano():
    cabecalho("MATRÍCULAS POR PLANO")
    if not dados.planos:
        print("Nenhum plano cadastrado.")
        return
    for plano in dados.planos:
        quantidade = contar_matriculas_ativas(plano["id"])
        receita = sum(m["valor_total"] for m in dados.matriculas
                      if m["id_plano"] == plano["id"] and m["status"] == "ativa")
        print(f"{plano['nome']:<20} {quantidade:>3} aluno(s)   {formatar_moeda(receita)}")


def alunos_por_faixa_etaria():
    cabecalho("ALUNOS POR FAIXA ETÁRIA")
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
        return
    total = len(dados.alunos)
    for descricao, minimo, maximo in FAIXAS_ETARIAS:
        quantidade = sum(1 for a in dados.alunos if minimo <= a["idade"] <= maximo)
        percentual = quantidade / total * 100
        print(f"{descricao:<18} {quantidade:>3} aluno(s)  ({percentual:.0f}%)")


def menu_relatorios():
    while True:
        cabecalho("RELATÓRIOS")
        print("1 - Resumo geral")
        print("2 - Alunos sem matrícula ativa")
        print("3 - Matrículas por plano")
        print("4 - Alunos por faixa etária")
        print("0 - Voltar ao menu principal")
        linha()
        opcao = ler_inteiro("Digite a opção desejada: ", 0, 4)

        if opcao == 0:
            break
        elif opcao == 1:
            resumo_geral()
        elif opcao == 2:
            alunos_sem_matricula()
        elif opcao == 3:
            matriculas_por_plano()
        elif opcao == 4:
            alunos_por_faixa_etaria()
        pausar()
