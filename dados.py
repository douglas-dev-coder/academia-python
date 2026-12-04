"""
Armazenamento dos dados em memória.

Todas as informações ficam em listas Python enquanto o programa está
aberto. Ao encerrar, os dados são perdidos (exigência do projeto).
"""

# Cada aluno é um dicionário: {id, nome, cpf, idade, telefone}
alunos = []

# Cada plano é um dicionário: {id, nome, valor_mensal, duracao_meses}
planos = []

# Cada matrícula é um dicionário: {id, id_aluno, id_plano, valor_total, status}
matriculas = []

# Contadores usados para gerar ids únicos e sequenciais
_proximo_id = {"alunos": 1, "planos": 1, "matriculas": 1}


def gerar_id(entidade):
    """Retorna o próximo id disponível da entidade e avança o contador."""
    novo_id = _proximo_id[entidade]
    _proximo_id[entidade] += 1
    return novo_id
