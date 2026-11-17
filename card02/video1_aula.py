# ==< Módulos e pacotes >==
print('Bem vindo!')

# Mostra o nome do módulo, rodando direto aparece __main__ e importado aparece o caminho
print(__name__)

# Mostra o pacote onde o arquivo está, rodando direto fica vazio
print(__package__)

# Função pronta do Python que devolve o valor absoluto
print(abs(-321))

# ==< Tipos básicos >==
# type mostra o tipo de cada valor
print(type(1))
print(type(1.1))
print(type('texto'))
print(type(False))
print(type(True))

# ==< Variáveis >==
# Não precisa declarar o tipo, o Python descobre sozinho
a = 3
b = 4.4

# Soma de int com float vira float
print(a + b)

texto = 'Sua idade e...'
idade = 23

# A f-string coloca as variáveis dentro do texto
print(f'{texto} {idade}')

# Multiplicar texto repete o texto
saudacao = 'bom dia '
print(3 * saudacao)

# Constante em maiúsculo é só uma convenção, o valor ainda pode mudar
PI = 3.14

# input lê o que o usuário digita como texto, float transforma em número
raio = float(input('Informe o raio da circunferencia? '))

# pow eleva o raio ao quadrado
area = PI * pow(raio, 2)
print(f'A area da circ é {area} m2.')

# ==< Listas >==
# Lista guarda vários valores em ordem e pode ser alterada
nums = [1, 2, 3]
print(type(nums))

# append adiciona no final
nums.append(4)
nums.append(5)
nums.append(6)
print(len(nums))

# Troca o valor da posição 3
nums[3] = 100

# insert coloca o valor na posição escolhida e empurra os outros
nums.insert(0, -200)

print(nums[6])
print(nums[-1])

print(nums)

# in verifica se o valor está na lista
print(2 in nums)

# ==< Tuplas >==
# Tupla é parecida com a lista mas não pode ser alterada
nomes = ('Ana', 'Bia', 'Gui', 'Leo', 'Ana')

print('Bia' in nomes)
print('bia' in nomes)

print(nomes[0])
print(nomes[1:3])
print(nomes[1:2])
print(nomes[1:-1])
print(nomes[2:])
print(nomes[:-2])
# Tupla com um item só precisa da vírgula no final
x = ('Bia',)
print(type(x))

print(len(nomes))
print(type(nomes))
print(nomes)

# ==< Conjuntos >==
# Conjunto usa chaves e não aceita valores repetidos
print({1, 2, 3})
print(type({1, 2, 3}))

# Os 3 repetidos ficam só uma vez
conj = {1, 2, 3, 3, 3, 3, 3, 3}

# Conjunto não tem ordem, então não dá para acessar por índice
# print(conj[1])

print(conj)
print(len(conj))

# ==< Dicionários >==
# Dicionário guarda pares de chave e valor
aluno = {
    'nome': 'Pedro Henrique',
    'nota': 9.2,
    'ativo': True
}

print(type(aluno))

# Acessa o valor pela chave
print(aluno['nome'])
print(aluno['nota'])
print(aluno['ativo'])

# Quantidade de chaves
print(len(aluno))

# ==< Operadores unários >==
# Operadores unários trabalham com um valor só
y = 4

print(not False)
print(not True)
print(--3)
print(-y)
print(+3)

# Python não tem ++ nem --, para somar ou subtrair 1 usa += ou -=
w = 12
w += 1
print(w)
w -= 1
print(w)

# ==< Operadores aritméticos >==
x = 10
y = 3

# Soma, subtração, multiplicação, divisão e resto da divisão
print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)

par = 34
impar = 33

# Resto da divisão por 2 mostra se o número é par ou ímpar
print(par % 2 == 0)
print(impar % 2 == 1)

# ==< Operadores relacionais >==
# Operadores relacionais comparam valores e devolvem True ou False
x = 7
y = 5

# Maior, maior ou igual, menor, menor ou igual, igual e diferente
print(x > y)
print(x >= y)
print(x < y)
print(x <= y)
print(x == y)
print(x != y)

# Texto e número nunca são iguais
print('5' != 5)

# ==< Operadores de atribuição >==
resultado = 2

# Forma curta de fazer a conta e guardar na mesma variável
resultado += 3 # resultado = resultado + 3
resultado -= 1 # resultado = resultado - 1
resultado *= 4 # resultado = resultado * 4
resultado /= 2 # resultado = resultado / 2
resultado %= 6 # resultado = resultado % 6

print(resultado)

# ==< Operadores lógicos >==
b1 = True
b2 = False
b3 = True

print(b1 and b2 and b3)
print(b1 or b2 or b3)
print(b1 != b2)
print(not b1)
print(not b2)

print(b1 and not b2 and b3)

x = 3
y = 4

# Dá para misturar operadores lógicos com relacionais
print(b1 and not b2 and x < y)

# ==< Operador ternário >==
lockdown = False
grana = 30

# Operador ternário escolhe um valor em uma linha só
# Se a condição for verdadeira usa o valor da esquerda, senão o da direita
status = 'Em casa' if lockdown or grana <= 100 else 'Uhuuuu'

print(status)

# ==< If parte 1 >==
# Lê a nota e se o aluno é comportado
nota = float(input('Informe a nota do aluno: '))
comportado = True if input('Comportado (y/n): ') == 'y' else False

# O bloco é definido pela indentação, não por chaves
if nota >= 9 and comportado:
    print('Duas palavras: para bens! :p')
    print('Quadro de Honra')
elif nota >= 7:
    print('Aprovado')
elif nota >= 5.5:
    print('Recuperação')
else:
    print('Reprovado')

# Essa linha está fora do if, então sempre roda
print(nota)

# ==< If parte 2 >==
# Valores que o Python considera verdadeiro ou falso
a = 'valor' # Texto com algo é verdadeiro
a = 0 # Zero é falso
a = -1 # Qualquer número diferente de zero é verdadeiro
a = -0.0001 # Mesmo bem perto de zero ainda é verdadeiro
a = '' # Texto vazio é falso
a = ' ' # Espaço conta como conteúdo, é verdadeiro
a = [] # Lista vazia é falsa
a = {} # Dicionário vazio é falso
a = [1, 2] # Lista com itens é verdadeira

# Só vale o último valor de a
if a:
    print('Existe!!!')
else:
    print('não existe ou zero ou vazio...')

# ==< For >==
# range com um valor vai de 0 até antes dele
for i in range(10):
    print(i, end=' ')

print('')

# range com início e fim
for i in range(1, 11):
    print(i, end=' ')

print('')

# O terceiro valor é o passo, aqui de 7 em 7
for i in range(1, 100, 7):
    print(i, end=' ')

print('')

# Passo negativo conta de trás para frente
for i in range(20, 0, -3):
    print(i, end=' ')

print('')

# Percorre os itens de uma lista
nums = [2, 4, 6, 8]

for n in nums:
    print(n, end=' ')

print('')

# Percorre cada letra de um texto
texto = 'Python é muito massa!'

for letra in texto:
    print(letra, end=' ')

print('')

# Percorre um conjunto, os repetidos aparecem uma vez só
for n in {1, 2, 3, 4, 5, 5, 5}:
    print(n, end=' ')

print('')

produto = {
    'nome': 'Caneta',
    'preco': 8.00,
    'desc': 0.5
}

# Percorrer o dicionário devolve as chaves
for atrib in produto:
    print(atrib, ': ', produto[atrib])

print('')

# items devolve a chave e o valor juntos
for atrib, valor in produto.items():
    print(atrib, ': ', valor)

print('')

# values devolve só os valores
for valor in produto.values():
    print(valor, end=' ')

print('')

# keys devolve só as chaves
for atrib in produto.keys():
    print(atrib, end=' ')

# ==< While >==
total = 0
nota = 0
qtde = 0

# while repete enquanto a condição for verdadeira
while nota != -1:
    nota = float(input('Informe a nota ou -1 para sair: '))
    if nota != -1:
        qtde += 1
        total += nota

print(f'A média da turma é {total / qtde}')

x = 10

# Zero é falso, então o laço para quando x chega em 0
while x:
    print(x)
    x -= 1

print('Fim')

# ==< Outros exemplos de laços >==
pessoas = ['Gui', 'Rebeca']
adj = ['Feio', 'Inteligente']

# Laço dentro de laço, combina cada pessoa com cada adjetivo
for p in pessoas:
    for a in adj:
        print(f'{p} é {a}!')

# pass deixa o bloco vazio sem dar erro
for i in [1, 2, 3]:
    pass

# continue pula para a próxima volta, aqui pula os ímpares
for i in range(1, 11):
    if i % 2:
        continue
    print(i, end=' ')

print(' ')

# break para o laço, aqui para quando chega no 5
for i in range(1, 11):
    if i == 5:
        break
    print(i, end=' ')

print(' ')

print('Fim')
