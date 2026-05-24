
# Simulador de Escalonamento Round Robin em Python

## Descrição

Este projeto implementa uma simulação do algoritmo de escalonamento
**Round Robin**, amplamente utilizado em Sistemas Operacionais para
gerenciamento de processos na CPU.

O programa recebe uma lista de processos, cada um com seu tempo de
execução, e realiza o escalonamento utilizando um **quantum fixo de 2
unidades de tempo**. Durante a execução, o sistema mostra qual processo
está sendo executado, quanto tempo resta para sua conclusão e o tempo
total acumulado.

## Objetivo

Demonstrar de forma prática o funcionamento do algoritmo **Round
Robin**, permitindo visualizar como ocorre a alternância entre processos
em um sistema operacional com escalonamento preemptivo.

## Funcionalidades

-   Receber uma lista de processos com nome e tempo de execução;
-   Aplicar o algoritmo de escalonamento Round Robin;
-   Utilizar quantum configurável;
-   Simular a execução em ciclos;
-   Exibir processo em execução, tempo restante, tempo total e
    finalização;
-   Informar quando todos os processos forem concluídos.

## Tecnologias Utilizadas

-   Python 3
-   collections.deque

## Estrutura do Projeto

``` bash
round-robin/
├── round_robin.py
└── README.md
```

## Como Funciona

1.  Os processos são inseridos em uma fila.
2.  O primeiro processo da fila é executado.
3.  O sistema executa o processo pelo menor valor entre quantum e tempo
    restante.
4.  Se o processo não terminar, retorna ao final da fila.
5.  Se terminar, é removido da fila.
6.  O processo continua até todos serem concluídos.

## Exemplo de Entrada

``` python
processos = [
    {"nome": "P1", "tempo": 10},
    {"nome": "P2", "tempo": 5},
    {"nome": "P3", "tempo": 8}
]

quantum = 2
```

## Execução

``` bash
python round_robin.py
```

## Conceitos Aplicados

-   Escalonamento de processos
-   Round Robin
-   Escalonamento preemptivo
-   Quantum
-   Gerenciamento de CPU
-   Filas
