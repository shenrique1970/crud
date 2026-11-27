from crud import CRUD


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

    print("\n===== SISTEMA ACADÊMICO =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Buscar aluno")
    print("4 - Exibir estatísticas")
    print("5 - Sair")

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

        alunos = crud.ler({
            "tabela": "alunos",
            "campos": {
                "todos": "*"
            }
        })

        print("\nLISTA DE ALUNOS")

        for aluno in alunos:
            print(aluno)

    # BUSCAR
    elif opcao == "3":

        id_aluno = int(input("Digite o ID: "))

        aluno = crud.buscar("alunos", id_aluno)

        if aluno:
            print("\nAluno encontrado:")
            print(aluno)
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

            soma_notas = 0

            for aluno in alunos:
                soma_notas += aluno[4]

            media = soma_notas / total

            print("\nESTATÍSTICAS")
            print("Quantidade de alunos:", total)
            print("Média geral:", round(media, 2))

    # SAIR
    elif opcao == "5":

        crud.fechar()

        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")