# Criando uma lista para representar a fila
fila = []

# Função para inserir um elemento na fila (enqueue)
def enqueue(fila, valor):
    fila.append(valor)  # adiciona o valor no FINAL da fila
    print(f"{valor} entrou na fila")

# Função para remover um elemento da fila (dequeue)
def dequeue(fila):
    # Verifica se a fila está vazia
    if len(fila) == 0:
        print("Fila vazia!")  # evita erro ao remover
    else:
        removido = fila.pop(0)  # remove o PRIMEIRO elemento da fila
        print(f"{removido} saiu da fila")

# =========================
# TESTES DO SISTEMA (Espiral 1)
# =========================

# Inserindo elementos na fila
enqueue(fila, 10)
enqueue(fila, 20)
enqueue(fila, 30)

# Removendo elementos da fila
dequeue(fila)
dequeue(fila)

# Exibindo o estado atual da fila
print("Fila atual:", fila)