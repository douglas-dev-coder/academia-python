"""
Ponto de entrada do sistema. Execute com:  python app.py
"""

from utils import cabecalho, linha, ler_inteiro
from alunos import menu_alunos
from planos import menu_planos
from matriculas import menu_matriculas
from relatorios import menu_relatorios
from exemplos import carregar_dados_exemplo


def exibir_menu_principal():
    cabecalho("ACADEMIA VIDA ATIVA", "Sistema de Gerenciamento")
    print("MENU PRINCIPAL")
    print("1 - Gerenciar Alunos")
    print("2 - Gerenciar Planos")
    print("3 - Matrículas")
    print("4 - Relatórios")
    print("9 - Carregar dados de exemplo")
    print("0 - Sair do Sistema")
    linha()


def main():
    while True:
        exibir_menu_principal()
        opcao = ler_inteiro("Digite a opção desejada: ", 0, 9)

        if opcao == 1:
            menu_alunos()
        elif opcao == 2:
            menu_planos()
        elif opcao == 3:
            menu_matriculas()
        elif opcao == 4:
            menu_relatorios()
        elif opcao == 9:
            carregar_dados_exemplo()
        elif opcao == 0:
            print("\nEncerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
