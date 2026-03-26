# =========================================
# IMPLEMENTAÇÃO DE FILA (FIFO)
# Espiral 1 - Sistema de Gerenciamento de Fila
# =========================================

# Lista utilizada para representar a fila
fila = []

# Função para inserir um elemento na fila (enqueue)
def enqueue(fila, valor):
    """
    Insere um elemento no final da fila.
    Parâmetros:
        fila: lista que representa a fila
        valor: elemento a ser inserido
    """
    fila.append(valor)  # adiciona o valor no FINAL da fila
    print(f"{valor} entrou na fila")

# Função para remover um elemento da fila (dequeue)
def dequeue(fila):
    """
    Remove um elemento do início da fila.
    Trata o caso de fila vazia para evitar erros.
    """
    if len(fila) == 0:
        print("Fila vazia!")  # evita erro ao remover
    else:
        removido = fila.pop(0)  # remove o PRIMEIRO elemento (FIFO)
        print(f"{removido} saiu da fila")

# =========================================
# TESTES DO SISTEMA (Validação do Espiral 1)
# =========================================

# Inserindo elementos na fila
enqueue(fila, 10)
enqueue(fila, 20)
enqueue(fila, 30)

# Removendo elementos da fila
dequeue(fila)
dequeue(fila)

# Exibindo o estado atual da fila
print("Fila atual:", fila)

'''
Saída do Código:
10 entrou na fila
20 entrou na fila
30 entrou na fila
10 saiu da fila
20 saiu da fila
Fila atual: [30]
'''
