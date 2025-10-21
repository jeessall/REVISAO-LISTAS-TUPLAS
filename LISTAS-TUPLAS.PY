🎯
Cenário: Lista de Frutas
Crie uma lista com 5 frutas diferentes e acesse o primeiro e último elemento.

📋 Variáveis que devem aparecer no código:
frutas - lista com as frutas
primeira_fruta - primeira fruta da lista
ultima_fruta - última fruta da lista

frutas = ["maçã", "banana", "laranja", "uva", "morango"]
primeira_fruta = frutas[0]
ultima_fruta = frutas[-1]
print(f"Primeira fruta: {primeira_fruta}")
print(f"Última fruta: {ultima_fruta}")


➕
Cenário: Lista de Compras
Crie uma lista vazia e adicione 3 itens usando append().

📋 Variáveis que devem aparecer no código:
compras - lista vazia inicial
item1, item2, item3 - itens a serem adicionados

compras = []
item1 = "pão"
item2 = "leite"
item3 = "ovos"
compras.append(item1)
compras.append(item2)
compras.append(item3)
print("Lista de compras:", compras)

➖
Cenário: Gerenciar Tarefas
Crie uma lista com 5 tarefas e remova a terceira tarefa.

📋 Variáveis que devem aparecer no código:
tarefas - lista com 5 tarefas
tarefa_removida - tarefa que foi removida

tarefas = ["estudar", "trabalhar", "exercitar", "ler", "descansar"]
tarefa_removida = tarefas.pop(2)
print("Tarefas atualizadas:", tarefas)
print("Tarefa removida:", tarefa_removida)

🔗
Cenário: Unir Listas
Crie duas listas e una-as em uma terceira lista.

📋 Variáveis que devem aparecer no código:
lista1 - primeira lista
lista2 - segunda lista
lista_completa - lista resultante da união

lista1 = [1, 2, 3]
lista2 = [4, 5, 6]
lista_completa = lista1 + lista2
print("Lista completa:", lista_completa)

✂️
Cenário: Extrair Parte da Lista
Crie uma lista com 10 números e extraia os elementos do índice 2 ao 7.

📋 Variáveis que devem aparecer no código:
numeros - lista com 10 números
parte_lista - parte fatiada da lista

numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
parte_lista = numeros[2:7]
print("Parte da lista:", parte_lista)

📊
Cenário: Ordenar Notas
Crie uma lista com notas de alunos e ordene em ordem crescente e decrescente.

📋 Variáveis que devem aparecer no código:
notas - lista com notas
notas_crescente - notas ordenadas crescentemente
notas_decrescente - notas ordenadas decrescentemente

notas = [7.5, 8.0, 6.5, 9.0, 5.5]
notas_crescente = sorted(notas)
notas_decrescente = sorted(notas, reverse=True)
print("Notas crescentes:", notas_crescente)
print("Notas decrescentes:", notas_decrescente)

🔢
Cenário: Análise de Votos
Conte quantas vezes um determinado elemento aparece em uma lista.

📋 Variáveis que devem aparecer no código:
votos - lista com votos
candidato - candidato a ser contado
quantidade - quantidade de votos do candidato

votos = ["Ana", "João", "Ana", "Maria", "João", "Ana"]
candidato = "Ana"
quantidade = votos.count(candidato)
print(f"{candidato} recebeu {quantidade} votos")

🔍
Cenário: Localizar Elemento
Encontre o índice de um elemento específico em uma lista.

📋 Variáveis que devem aparecer no código:
nomes - lista de nomes
nome_procurado - nome a ser encontrado
indice - índice do nome encontrado

nomes = ["Alice", "Bruno", "Carla", "Daniel", "Eduardo"]
nome_procurado = "Carla"
indice = nomes.index(nome_procurado)
print(f"{nome_procurado} está no índice {indice}")

🔄
Cenário: Reverter Ordem
Inverta a ordem dos elementos em uma lista.

📋 Variáveis que devem aparecer no código:
letras - lista original
letras_invertidas - lista invertida

letras = ["A", "B", "C", "D", "E"]
letras_invertidas = list(reversed(letras))
print("Lista original:", letras)
print("Lista invertida:", letras_invertidas)

🗑️
Cenário: Resetar Lista
Crie uma lista com elementos e depois remova todos os elementos.

📋 Variáveis que devem aparecer no código:
elementos - lista inicial
copia_elementos - cópia da lista original

elementos = ["item1", "item2", "item3", "item4"]
copia_elementos = elementos.copy()
elementos.clear()
print("Lista original:", copia_elementos)
print("Lista após clear():", elementos)

⚡
Cenário: Quadrado dos Números
Crie uma lista com os quadrados dos números de 1 a 10 usando list comprehension.

📋 Variáveis que devem aparecer no código:
quadrados - lista com quadrados

quadrados = [x**2 for x in range(1, 11)]
print("Quadrados de 1 a 10:", quadrados)

🎯
Cenário: Números Pares
Filtre apenas os números pares de uma lista usando list comprehension.

📋 Variáveis que devem aparecer no código:
numeros - lista original
pares - lista com números pares

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = [x for x in numeros if x % 2 == 0]
print("Números pares:", pares)

📚
Cenário: Matriz 3x3
Crie uma matriz 3x3 (lista de listas) e acesse um elemento específico.

📋 Variáveis que devem aparecer no código:
matriz - matriz 3x3
elemento - elemento específico

matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
elemento = matriz[1][2]  # linha 1, coluna 2
print("Matriz:", matriz)
print("Elemento na linha 1, coluna 2:", elemento)

lista_aninhada = [[1, 2], [3, 4], [5, 6]]
lista_plana = []
for sublista in lista_aninhada:
    lista_plana.extend(sublista)
print("Lista plana:", lista_plana)

📦
Cenário: Lista de Listas para Lista Simples
Converta uma lista de listas em uma única lista.

📋 Variáveis que devem aparecer no código:
lista_aninhada - lista de listas
lista_plana - lista simplificada

lista_aninhada = [[1, 2], [3, 4], [5, 6]]
lista_plana = []
for sublista in lista_aninhada:
    lista_plana.extend(sublista)
print("Lista plana:", lista_plana)

🤝
Cenário: Combinar Listas
Combine elementos de duas listas usando zip().

📋 Variáveis que devem aparecer no código:
nomes - lista de nomes
idades - lista de idades
pessoas - lista combinada

nomes = ["Ana", "João", "Maria"]
idades = [25, 30, 28]
pessoas = list(zip(nomes, idades))
print("Pessoas:", pessoas)

📅
Cenário: Dias da Semana
Crie uma tupla com os dias da semana e acesse o terceiro dia.

📋 Variáveis que devem aparecer no código:
dias_semana - tupla com dias
terceiro_dia - terceiro elemento

dias_semana = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo")
terceiro_dia = dias_semana[2]
print("Dias da semana:", dias_semana)
print("Terceiro dia:", terceiro_dia)

1️⃣
Cenário: Tupla Unitária
Crie uma tupla com apenas um elemento e verifique seu tipo.

📋 Variáveis que devem aparecer no código:
tupla_unitaria - tupla com um elemento
tipo_tupla - tipo da variável

tupla_unitaria = ("único",)
tipo_tupla = type(tupla_unitaria)
print("Tupla:", tupla_unitaria)
print("Tipo:", tipo_tupla)

📦
Cenário: Coordenadas
Crie uma tupla com coordenadas (x, y, z) e desempacote em variáveis separadas.

📋 Variáveis que devem aparecer no código:
coordenadas - tupla com coordenadas
x, y, z - variáveis desempacotadas

coordenadas = (10, 20, 30)
x, y, z = coordenadas
print(f"Coordenadas: {coordenadas}")
print(f"x: {x}, y: {y}, z: {z}")

🔄
Cenário: Conversão de Tipos
Converta uma lista em tupla e vice-versa.

📋 Variáveis que devem aparecer no código:
lista_cores - lista original
tupla_cores - tupla convertida
lista_nova - lista convertida de volta

lista_cores = ["vermelho", "verde", "azul"]
tupla_cores = tuple(lista_cores)
lista_nova = list(tupla_cores)
print("Lista original:", lista_cores)
print("Tupla:", tupla_cores)
print("Lista convertida:", lista_nova)

🔢
Cenário: Sequência Numérica
Crie uma tupla com números de 1 a 10 usando range().

📋 Variáveis que devem aparecer no código:
numeros_tupla - tupla com números

numeros_tupla = tuple(range(1, 11))
print("Tupla com números de 1 a 10:", numeros_tupla)

📈
Cenário: Análise de Temperaturas
Encontre a maior e menor temperatura em uma lista.

📋 Variáveis que devem aparecer no código:
temperaturas - lista de temperaturas
maior_temp - maior temperatura
menor_temp - menor temperatura

temperaturas = [22, 25, 19, 30, 18, 27, 23]
maior_temp = max(temperaturas)
menor_temp = min(temperaturas)
print(f"Maior temperatura: {maior_temp}°C")
print(f"Menor temperatura: {menor_temp}°C")

📊
Cenário: Cálculo de Média
Calcule a soma e média de uma lista de números.

📋 Variáveis que devem aparecer no código:
valores - lista de valores
soma - soma dos valores
media - média dos valores

valores = [10, 15, 20, 25, 30]
soma = sum(valores)
media = soma / len(valores)
print(f"Soma: {soma}")
print(f"Média: {media:.2f}")

🎯
Cenário: Produtos em Estoque
Filtre produtos com preço acima de R$ 50,00.

📋 Variáveis que devem aparecer no código:
produtos - lista de produtos
precos - lista de preços
produtos_caros - produtos filtrados

produtos = ["Notebook", "Mouse", "Teclado", "Monitor", "Tablet"]
precos = [1500, 45, 120, 800, 300]
produtos_caros = [(produto, preco) for produto, preco in zip(produtos, precos) if preco > 50]
print("Produtos caros:", produtos_caros)

✨
Cenário: Remover Duplicatas
Remova elementos duplicados de uma lista.

📋 Variáveis que devem aparecer no código:
lista_com_duplicatas - lista original
lista_sem_duplicatas - lista sem duplicatas

lista_com_duplicatas = [1, 2, 2, 3, 4, 4, 5, 1, 6]
lista_sem_duplicatas = list(set(lista_com_duplicatas))
print("Lista original:", lista_com_duplicatas)
print("Lista sem duplicatas:", lista_sem_duplicatas)

🔢
Cenário: Frequência de Palavras
Conte a frequência de cada palavra em uma lista.

📋 Variáveis que devem aparecer no código:
palavras - lista de palavras
frequencia - dicionário com frequências

palavras = ["python", "java", "python", "c", "java", "python"]
frequencia = {}
for palavra in palavras:
    frequencia[palavra] = frequencia.get(palavra, 0) + 1
print("Frequência das palavras:", frequencia)



