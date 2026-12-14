
tarefas = []

def adicionar_tarefa():
    tarefa = input("Digite sua tarefa: ")

    tarefas.append({
        "nome": tarefa,
        "concluida": False
    })

    print("Tarefa adicionada!")

def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    for indice, tarefa in enumerate(tarefas, start=1):
        status = "Concluída" if tarefa["concluida"] else "Pendente"
        print(f"{indice}. {tarefa['nome']} - {status}")

def concluir_tarefa():
    listar_tarefas()

    if not tarefas:
        return

    numero = int(input("Digite o número da tarefa: "))

    if 1 <= numero <= len(tarefas):
        tarefas[numero - 1]["concluida"] = True
        print("Tarefa concluída!")
    else:
        print("Número inválido!")

while True:
    print("\n===== TASKFLOW =====")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_tarefa()
    elif opcao == "2":
        listar_tarefas()
    elif opcao == "3":
        concluir_tarefa()
    elif opcao == "4":
        print("Até logo!")
        break
    else:
        print("Opção inválida!")
