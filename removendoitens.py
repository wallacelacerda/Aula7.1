frutas = ['maçã', 'banana', 'laranja', 'uva']

# 1. Usando remove() para deletar pelo VALOR
frutas.remove('laranja')

# 2. Usando pop() para deletar pelo ÍNDICE (ex: índice 1, que é a 'banana')
fruta_removida = frutas.pop(1)

# Exibindo a lista resultante e o item que foi retirado
print(frutas)
print("Item retirado:", fruta_removida)