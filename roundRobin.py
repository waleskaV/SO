from collections import deque
#Criação da função round_robin, onde vai receber (processos) que será a lista com os processos
#(quantum) tempo máximo que cada processo pode usar a CPU por vez
def round_robin(processos, quantum):
    fila = deque(processos)

    tempo_total = 0

#Laço que vai continuar executando enquanto existir processos na fila.
    while fila:
        # Remove o primeiro processo da fila
        processo = fila.popleft()

        nome = processo["nome"]
        tempo_restante = processo["tempo"]

        # Define quanto tempo o processo vai executar.
        tempo_execucao = min(quantum, tempo_restante)

        print(f"{nome} executando por {tempo_execucao} unidade(s) de tempo.")

        # Atualiza o tempo restante do processo
        processo["tempo"] -= tempo_execucao

        # Atualiza o tempo total da simulação
        tempo_total += tempo_execucao

        #Mostra quanto ainda falta para aquele processo terminar.
        print(f"Tempo restante de {nome}: {processo['tempo']}")
        #Mostra quanto tempo total já passou.
        print(f"Tempo total até agora: {tempo_total}\n")

        # Se o processo ainda não terminou, volta para o final da fila
        if processo["tempo"] > 0:
            #Coloca o processo no final da fila.
            fila.append(processo)
        else:
            print(f"{nome} finalizado no tempo {tempo_total}.\n")

    print("processos finalizados!")

#Cenário de simulação
processos = [
    {"nome": "P1", "tempo": 10},
    {"nome": "P2", "tempo": 5},
    {"nome": "P3", "tempo": 8}
]

#Quantum definido: 2 unidades de tempo.
quantum = 2

round_robin(processos, quantum)