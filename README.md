# Academia Vida Ativa — Sistema de Gerenciamento

Sistema em Python, executado pelo terminal, para gerenciar **alunos**, **planos** e **matrículas** de uma academia.

> Projeto avaliativo da disciplina **Coding** — Tecnólogo em ADS, UNINASSAU João Pessoa.

## Integrantes
- Douglas Soares (@douglas-dev-coder)
- Bianca Menezes (@biancama08)

## Objetivo
Uma academia precisa controlar quem são seus alunos, quais planos oferece e quem está matriculado em qual plano. Sem um sistema, é comum ter CPF duplicado, aluno com duas matrículas ao mesmo tempo, plano excluído com alunos dentro e dificuldade para saber quanto a academia tem a receber.

Este sistema resolve esses problemas com cadastros validados, regras de negócio e relatórios, tudo pelo terminal.

## Funcionalidades

### 1. Alunos (CRUD)
- Cadastrar, listar, buscar por nome, alterar e excluir.
- Na listagem, cada aluno mostra se está matriculado ou não.

### 2. Planos (CRUD)
- Cadastrar, listar, consultar, alterar e excluir.
- A consulta mostra o valor total do plano e quantas matrículas ativas ele tem.

### 3. Matrículas
- Nova matrícula (liga um aluno a um plano), com resumo de valores antes de confirmar.
- Listar todas, consultar o histórico de um aluno, trocar de plano e cancelar.

### 4. Relatórios
- Resumo geral (totais e receita das matrículas ativas).
- Alunos sem matrícula ativa.
- Matrículas e receita por plano.
- Alunos por faixa etária.

### 9. Dados de exemplo
- Carrega 5 alunos, 4 planos e 4 matrículas fictícios para demonstração.
- Só funciona com o sistema vazio, logo após abrir o programa.

## Regras de negócio
| Entidade | Regra |
|---|---|
| Aluno | CPF obrigatório, com 11 dígitos, sem repetição e sem todos os dígitos iguais |
| Aluno | Idade entre 14 e 100 anos |
| Aluno | Telefone com DDD (10 ou 11 dígitos) |
| Aluno | Não pode ser excluído se tiver matrícula ativa |
| Plano | Nome não pode se repetir |
| Plano | Valor mensal mínimo de R$ 1,00 |
| Plano | Duração de 1, 3, 6 ou 12 meses |
| Plano | Não pode ser excluído se tiver matrícula ativa |
| Matrícula | Cada aluno pode ter apenas uma matrícula ativa |
| Matrícula | Desconto de 5% no plano de 6 meses e 10% no de 12 meses |
| Matrícula | O valor é guardado na matrícula: mudar o preço do plano não altera contratos já feitos |
| Matrícula | Cancelar não apaga: o status muda para "cancelada" e fica no histórico |

## Como executar
Requisito: **Python 3.8 ou superior**. Não há bibliotecas externas.

```bash
git clone https://github.com/douglas-dev-coder/academia-python.git
cd academia-python
python app.py
```

Dica: ao abrir, use a opção **9** para carregar dados de exemplo e testar tudo rapidamente.

**Atenção:** os dados ficam somente em memória (listas Python). Ao sair do programa, tudo é apagado.

## Organização do código
```
academia-python/
├── app.py          # Ponto de entrada e menu principal
├── dados.py        # Listas em memória (alunos, planos, matrículas) e geração de ids
├── utils.py        # Leitura de dados com validação, cabeçalhos e formatação de moeda
├── alunos.py       # CRUD de alunos e suas regras
├── planos.py       # CRUD de planos e suas regras
├── matriculas.py   # Matrículas: ligação aluno ↔ plano, descontos e cancelamento
├── relatorios.py   # Relatórios (somente leitura)
└── exemplos.py     # Carga de dados fictícios para demonstração
```

- Cada registro é um **dicionário** guardado em uma **lista** dentro de `dados.py`.
- Os ids são gerados por `dados.gerar_id()`, sempre sequenciais e únicos.
- Toda entrada do usuário passa pelas funções de `utils.py` (`ler_inteiro`, `ler_decimal`, `ler_texto`), que repetem a pergunta até o valor ser válido. Por isso o programa não "quebra" se o usuário digitar letras no lugar de números.
- Cada módulo tem uma função `menu_...()` chamada pelo `app.py`. Os módulos reaproveitam funções uns dos outros. Por exemplo, `matriculas.py` usa `selecionar_aluno()` de `alunos.py` e `selecionar_plano()` de `planos.py`.

## Desenvolvimento colaborativo (GitHub)
Cada funcionalidade foi feita em uma branch própria e entrou na `main` por Pull Request, revisado e aprovado pelo outro integrante.

| PR | Branch | Autor(a) | Revisor(a) |
|---|---|---|---|
| #1 Estrutura base | `feature/estrutura-base` | Douglas | Bianca |
| #2 CRUD de Alunos | `feature/alunos` | Douglas | Bianca |
| #3 CRUD de Planos | `feature/planos` | Bianca | Douglas |
| #4 Matrículas | `feature/matriculas` | Douglas | Bianca |
| #5 Relatórios e dados de exemplo | `feature/relatorios` | Bianca | Douglas |
| #6 Documentação | `docs/readme` | Bianca | Douglas |

## Uso de Inteligência Artificial
Usamos o **Claude (Anthropic)** como assistente durante o desenvolvimento. Todo código gerado foi lido, testado e explicado pelo grupo antes de entrar no repositório.

### Prompt 1: Planejamento do projeto
> "Como dito no arquivo, utilizar repositório compartilhado, branches, commits e Pull Requests durante o desenvolvimento, então devo receber o projeto por partes para que possamos utilizar o GitHub. Antes de mais nada, necessito de perguntas suas antes de algumas investidas no código."
> (enviado junto com o PDF do enunciado)

- **Objetivo:** planejar o projeto a partir do enunciado, sem receber o código pronto de uma vez, para que o desenvolvimento ficasse dividido em partes com branches e PRs.
- **Resultado:** a IA perguntou o tema, o número de integrantes, a situação do repositório e o tamanho do escopo. Com as respostas (Academia, 2 pessoas, escopo médio), montou um plano de 6 partes com uma branch para cada uma e dividiu as tarefas entre os dois integrantes.

### Prompt 2: Correção de erro no Git
> "C:\Users\Dream>git clone https://github.com/USUARIO/academia-python.git
> remote: Repository not found.
> fatal: repository '...' not found"

- **Objetivo:** entender por que o `git clone` falhou.
- **Resultado:** a IA explicou que `USUARIO` era um marcador e precisava ser trocado pelo nome de usuário real do GitHub. Mostrou também onde copiar a URL certa (botão **Code**). O clone funcionou em seguida.

### Prompt 3: Entendendo o fluxo de Pull Request
> "Quem deveria ter feito o merge era eu, certo?"

- **Objetivo:** tirar a dúvida sobre quem deve aprovar e mesclar um PR.
- **Resultado:** a IA explicou que a boa prática é **quem não escreveu o código revisar e fazer o merge**, e que o PR #3 continuava válido porque a aprovação ficou registrada. A partir daí, seguimos essa regra nos PRs seguintes.
