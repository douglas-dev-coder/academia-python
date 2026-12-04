"""
Módulo de Alunos: cadastro, consulta, alteração e exclusão (CRUD).

Regras de negócio:
- CPF obrigatório, com 11 dígitos, não pode ter todos os dígitos iguais
  e não pode se repetir entre alunos.
- Idade entre 14 e 100 anos.
- Telefone com DDD (10 ou 11 dígitos).
- Aluno com matrícula ativa não pode ser excluído.
"""

import dados
from utils import cabecalho, linha, pausar, ler_texto, ler_inteiro, confirmar

IDADE_MINIMA = 14
IDADE_MAXIMA = 100


# ---------------------------------------------------------------
# Funções auxiliares (também usadas por outros módulos)
# ---------------------------------------------------------------

def somente_digitos(texto):
    """Remove pontos, traços, espaços etc. e deixa só os números."""
    return "".join(caractere for caractere in texto if caractere.isdigit())


def formatar_cpf(cpf):
    """12345678901 -> 123.456.789-01"""
    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"


def buscar_aluno_por_id(id_aluno):
    """Retorna o aluno com o id informado, ou None se não existir."""
    for aluno in dados.alunos:
        if aluno["id"] == id_aluno:
            return aluno
    return None


def buscar_aluno_por_cpf(cpf):
    """Retorna o aluno com o CPF informado, ou None se não existir."""
    for aluno in dados.alunos:
        if aluno["cpf"] == cpf:
            return aluno
    return None


def aluno_tem_matricula_ativa(id_aluno):
    """Verifica se o aluno possui alguma matrícula com status 'ativa'."""
    for matricula in dados.matriculas:
        if matricula["id_aluno"] == id_aluno and matricula["status"] == "ativa":
            return True
    return False


def validar_cpf(cpf, id_ignorar=None):
    """
    Retorna uma mensagem de erro, ou None se o CPF for válido.
    id_ignorar permite que o próprio aluno mantenha o seu CPF na alteração.
    """
    if len(cpf) != 11:
        return "CPF inválido: deve ter 11 dígitos."
    if cpf == cpf[0] * 11:
        return "CPF inválido: todos os dígitos são iguais."
    existente = buscar_aluno_por_cpf(cpf)
    if existente is not None and existente["id"] != id_ignorar:
        return "Já existe um aluno cadastrado com este CPF."
    return None


def validar_telefone(telefone):
    """Retorna uma mensagem de erro, ou None se o telefone for válido."""
    if len(telefone) not in (10, 11):
        return "Telefone inválido: informe DDD + número (10 ou 11 dígitos)."
    return None


def exibir_aluno(aluno):
    """Mostra os dados de um aluno em uma linha."""
    situacao = "matriculado" if aluno_tem_matricula_ativa(aluno["id"]) else "sem matrícula"
    print(f"[{aluno['id']}] {aluno['nome']} | CPF: {formatar_cpf(aluno['cpf'])} | "
          f"Idade: {aluno['idade']} | Tel: {aluno['telefone']} | {situacao}")


def selecionar_aluno():
    """Pede o id de um aluno e o retorna. Retorna None se não existir."""
    id_aluno = ler_inteiro("Informe o ID do aluno: ", minimo=1)
    aluno = buscar_aluno_por_id(id_aluno)
    if aluno is None:
        print("Aluno não encontrado.")
    return aluno


# ---------------------------------------------------------------
# Operações do CRUD
# ---------------------------------------------------------------

def cadastrar_aluno():
    cabecalho("CADASTRAR ALUNO")
    nome = ler_texto("Nome completo: ").title()

    while True:
        cpf = somente_digitos(ler_texto("CPF (somente números): "))
        erro = validar_cpf(cpf)
        if erro is None:
            break
        print(erro)

    idade = ler_inteiro("Idade: ", IDADE_MINIMA, IDADE_MAXIMA)

    while True:
        telefone = somente_digitos(ler_texto("Telefone com DDD: "))
        erro = validar_telefone(telefone)
        if erro is None:
            break
        print(erro)

    aluno = {
        "id": dados.gerar_id("alunos"),
        "nome": nome,
        "cpf": cpf,
        "idade": idade,
        "telefone": telefone,
    }
    dados.alunos.append(aluno)
    print(f"\nAluno cadastrado com sucesso! ID: {aluno['id']}")


def listar_alunos():
    cabecalho("LISTA DE ALUNOS")
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
        return
    for aluno in dados.alunos:
        exibir_aluno(aluno)
    linha()
    print(f"Total: {len(dados.alunos)} aluno(s)")


def buscar_alunos_por_nome():
    cabecalho("BUSCAR ALUNO")
    termo = ler_texto("Digite o nome (ou parte dele): ").lower()
    encontrados = [aluno for aluno in dados.alunos if termo in aluno["nome"].lower()]
    if not encontrados:
        print("Nenhum aluno encontrado.")
        return
    for aluno in encontrados:
        exibir_aluno(aluno)


def alterar_aluno():
    cabecalho("ALTERAR ALUNO")
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
        return
    aluno = selecionar_aluno()
    if aluno is None:
        return

    exibir_aluno(aluno)
    print("\nDeixe em branco e aperte ENTER para manter o valor atual.")

    novo_nome = ler_texto(f"Nome [{aluno['nome']}]: ", obrigatorio=False)
    if novo_nome:
        aluno["nome"] = novo_nome.title()

    while True:
        entrada = ler_texto(f"CPF [{formatar_cpf(aluno['cpf'])}]: ", obrigatorio=False)
        if not entrada:
            break
        novo_cpf = somente_digitos(entrada)
        erro = validar_cpf(novo_cpf, id_ignorar=aluno["id"])
        if erro is None:
            aluno["cpf"] = novo_cpf
            break
        print(erro)

    while True:
        entrada = ler_texto(f"Idade [{aluno['idade']}]: ", obrigatorio=False)
        if not entrada:
            break
        if entrada.isdigit() and IDADE_MINIMA <= int(entrada) <= IDADE_MAXIMA:
            aluno["idade"] = int(entrada)
            break
        print(f"Idade inválida: deve estar entre {IDADE_MINIMA} e {IDADE_MAXIMA}.")

    while True:
        entrada = ler_texto(f"Telefone [{aluno['telefone']}]: ", obrigatorio=False)
        if not entrada:
            break
        novo_telefone = somente_digitos(entrada)
        erro = validar_telefone(novo_telefone)
        if erro is None:
            aluno["telefone"] = novo_telefone
            break
        print(erro)

    print("\nAluno alterado com sucesso!")


def excluir_aluno():
    cabecalho("EXCLUIR ALUNO")
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
        return
    aluno = selecionar_aluno()
    if aluno is None:
        return

    # Regra de negócio: não excluir quem tem matrícula ativa
    if aluno_tem_matricula_ativa(aluno["id"]):
        print("Não é possível excluir: o aluno possui matrícula ativa.")
        print("Cancele a matrícula antes de excluir o aluno.")
        return

    exibir_aluno(aluno)
    if confirmar("Confirma a exclusão deste aluno?"):
        dados.alunos.remove(aluno)
        print("Aluno excluído com sucesso!")
    else:
        print("Exclusão cancelada.")


# ---------------------------------------------------------------
# Menu do módulo
# ---------------------------------------------------------------

def menu_alunos():
    while True:
        cabecalho("GERENCIAR ALUNOS")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Buscar aluno por nome")
        print("4 - Alterar aluno")
        print("5 - Excluir aluno")
        print("0 - Voltar ao menu principal")
        linha()
        opcao = ler_inteiro("Digite a opção desejada: ", 0, 5)

        if opcao == 0:
            break
        elif opcao == 1:
            cadastrar_aluno()
        elif opcao == 2:
            listar_alunos()
        elif opcao == 3:
            buscar_alunos_por_nome()
        elif opcao == 4:
            alterar_aluno()
        elif opcao == 5:
            excluir_aluno()
        pausar()
