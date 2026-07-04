# Agendador de Tarefas

tarefas = []

while True:
    print("\n====== AGENDADOR DE TAREFAS ======")
    print("1 - Cadastrar tarefa")
    print("2 - Listar tarefas")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\n--- Cadastro de Tarefa ---")

        descricao = input("Descrição da tarefa: ")
        data = input("Data (dd/mm/aaaa): ")
        hora_inicio = input("Hora de início (hh:mm): ")
        hora_termino = input("Hora de término (hh:mm): ")

        tarefa = {
            "descricao": descricao,
            "data": data,
            "hora_inicio": hora_inicio,
            "hora_termino": hora_termino
        }

        tarefas.append(tarefa)

        print("\nTarefa cadastrada com sucesso!")

    elif opcao == "2":
        print("\n====== LISTA DE TAREFAS ======")

        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"\nTarefa {i}")
                print(f"Descrição   : {tarefa['descricao']}")
                print(f"Data        : {tarefa['data']}")
                print(f"Início      : {tarefa['hora_inicio']}")
                print(f"Término     : {tarefa['hora_termino']}")

    elif opcao == "3":
        print("\nPrograma encerrado.")
        break

    else:
        print("\nOpção inválida! Tente novamente.")