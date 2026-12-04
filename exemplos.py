"""
Carrega dados fictícios para demonstrar o sistema (útil no vídeo).
Só funciona com o sistema vazio, para não misturar com dados reais
nem quebrar as regras de CPF e nome de plano únicos.
"""

import dados
from utils import cabecalho, pausar, confirmar
from matriculas import calcular_valores


def carregar_dados_exemplo():
    cabecalho("DADOS DE EXEMPLO")
    if dados.alunos or dados.planos or dados.matriculas:
        print("O sistema já possui dados. Os exemplos só podem ser")
        print("carregados com o sistema vazio (logo após abrir).")
        pausar()
        return

    if not confirmar("Carregar alunos, planos e matrículas de exemplo?"):
        return

    planos_exemplo = [
        ("Mensal", 99.90, 1),
        ("Trimestral", 89.90, 3),
        ("Semestral", 84.90, 6),
        ("Anual", 79.90, 12),
    ]
    for nome, valor, meses in planos_exemplo:
        dados.planos.append({
            "id": dados.gerar_id("planos"),
            "nome": nome,
            "valor_mensal": valor,
            "duracao_meses": meses,
        })

    alunos_exemplo = [
        ("Ana Souza", "52998224725", 22, "83988887777"),
        ("Bruno Lima", "11144477735", 35, "83977776666"),
        ("Carla Dias", "39053344705", 16, "83966665555"),
        ("Diego Alves", "86288366757", 61, "8332221111"),
        ("Elisa Rocha", "71428793860", 28, "83955554444"),
    ]
    for nome, cpf, idade, telefone in alunos_exemplo:
        dados.alunos.append({
            "id": dados.gerar_id("alunos"),
            "nome": nome,
            "cpf": cpf,
            "idade": idade,
            "telefone": telefone,
        })

    # (id do aluno, id do plano, status)
    matriculas_exemplo = [(1, 4, "ativa"), (2, 1, "ativa"), (3, 3, "ativa"),
                          (5, 2, "cancelada")]
    for id_aluno, id_plano, status in matriculas_exemplo:
        plano = dados.planos[id_plano - 1]
        _, _, valor_total = calcular_valores(plano)
        dados.matriculas.append({
            "id": dados.gerar_id("matriculas"),
            "id_aluno": id_aluno,
            "id_plano": id_plano,
            "valor_total": valor_total,
            "status": status,
        })

    print("\nDados carregados: 5 alunos, 4 planos e 4 matrículas.")
    pausar()
