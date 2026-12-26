from crud import CRUD
from rich import print
from rich.panel import Panel


crud = CRUD()


# criação da tabela alunos
crud.criar_tabela({
    "tabela": "alunos",
    "campos": {
        "matricula": "INTEGER",
        "nome": "TEXT",
        "curso": "TEXT",
        "nota": "REAL"
    }
})


while True:

    menu = (
             f"1 - Cadastrar aluno\n"
             f"2 - Listar alunos\n"
             f"3 - Buscar aluno\n"
             f"4 - Exibir estatísticas\n"
             f"5 - Sair\n"
    )

    panel = Panel(
        menu,
        title="\nSISTEMA ACADÊMICO",
        border_style="magenta",
        padding=(1, 2),
        expand=False,
    )
    print(panel)

    opcao = input("Escolha uma opção: ")

    # CADASTRAR
    if opcao == "1":

        matricula = int(input("Matrícula: "))
        nome = input("Nome: ")
        curso = input("Curso: ")
        nota = float(input("Nota: "))

        crud.inserir({
            "tabela": "alunos",
            "campos": {
                "matricula": matricula,
                "nome": nome,
                "curso": curso,
                "nota": nota
            }
        })

        print("Aluno cadastrado!")

    # LISTAR
    elif opcao == "2":
        # Listar todos os alunos cadastrados
        alunos = crud.ler({
            "tabela": "alunos",
            "campos": {
                "todos": "*"
            }
        })

        if not alunos:
            # Caso não haja alunos cadastrados, exibir uma mensagem informando que 
            # não há alunos cadastrados
            print(Panel(
                "Nenhum aluno cadastrado.",
                title="LISTA DE ALUNOS",
                border_style="yellow",
                expand=False,
            ))
        else:
            for aluno in alunos:
                # Desempacotando os valores da tupla
                id_aluno, matricula, nome, curso, nota = aluno
                # para cada aluno, exibir as informações em um painel com o título "Aluno {id_aluno}" e as informações do aluno,
                # com borda azul
                print(Panel(
                    f"[bold]Matrícula:[/] {matricula}\n"
                    f"[bold]Nome:[/] {nome}\n"
                    f"[bold]Curso:[/] {curso}\n"
                    f"[bold]Nota:[/] {nota}",
                    title=f"Aluno {id_aluno}",
                    border_style="cyan",
                    expand=False,
                ))

    # BUSCAR
    elif opcao == "3":

        id_aluno = int(input("Digite o ID: "))

        aluno = crud.buscar("alunos", id_aluno)

        if aluno:
            id_aluno, matricula, nome, curso, nota = aluno

            print(Panel(
                f"[bold]Matrícula:[/] {matricula}\n"
                f"[bold]Nome:[/] {nome}\n"
                f"[bold]Curso:[/] {curso}\n"
                f"[bold]Nota:[/] {nota}",
                title=f"Aluno encontrado",
                border_style="cyan",
                expand=False,
            ))
        else:
            print("Aluno não encontrado.")

    # ESTATÍSTICAS
    elif opcao == "4":

        alunos = crud.ler({
            "tabela": "alunos",
            "campos": {
                "todos": "*"
            }
        })

        if len(alunos) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            total = len(alunos)
            soma_notas = sum(aluno[4] for aluno in alunos)
            media = soma_notas / total

            print(Panel(
                f"Quantidade de alunos: {total}\n"
                f"Média geral: {media:.2f}",
                title="ESTATÍSTICAS",
                border_style="cyan",
                expand=False,
            ))
    # SAIR
    elif opcao == "5":

        crud.fechar()

        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")