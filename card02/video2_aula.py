# ==< Funções básicas >==
# Função com valores padrão, se não passar nada usa Pessoa e 20
def saudacao(nome='Pessoa', idade=20):
    print(f'Bom dia {nome}!\nVocê nem parece ter {idade} anos!')

# Só roda quando o arquivo é executado direto, não quando é importado
if __name__ == '__main__':
    saudacao('Ana', idade=30)

# return devolve o resultado para quem chamou a função
def soma_e_multi(a, b, x):
    return a + b * x

saudacao()
saudacao('Maria')
saudacao('Joao', 33)
saudacao(idade=89)

a = soma_e_multi(a=2, b=3, x=10) # Parâmetros nomeados podem vir em qualquer ordem
b = soma_e_multi(x=20, a=1, b=5)
print(a + b)

# ==< Funções com *args e **kwargs >==
# *nums recebe quantos valores quiser e guarda em uma tupla
def soma(*nums):
    total = 0
    for n in nums:
        total += n
    return total

# **kwargs recebe parâmetros nomeados e guarda em um dicionário
def resultado_final(**kwargs):
    status = 'aprovado(a)' if kwargs['nota'] >= 7 else 'reprovado(a)'
    return f'{kwargs["nome"]} foi {status}'

print(soma(1))
print(soma(1, 2, 3))
print(soma(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))

print(resultado_final(nome='Pedro', nota=7.3))

# ==< Programação funcional >==
def soma(a, b):
    return a + b

def sub(a, b):
    return a - b

# Função também é objeto, então dá para guardar em variável
somar = soma
print(somar(3, 4))

# Recebe uma função como parâmetro e usa ela
def operacao_aritmetica(fn, op1, op2):
    return fn(op1, op2)

resultado = operacao_aritmetica(soma, 13, 48)
print(resultado)

resultado = operacao_aritmetica(sub, 13, 48)
print(resultado)

# Função que devolve outra função
def soma_parcial(a):
    def concluir_soma(b):
        return a + b
    return concluir_soma

# A primeira parte da conta fica guardada e é reaproveitada
soma_1 = soma_parcial(1)
r1 = soma_1(2)
r2 = soma_1(3)
r3 = soma_1(4)

fn = soma_parcial(10)
resultado_final = fn(12)

# Também dá para chamar direto
resultado_final = soma_parcial(10)(12)
print(resultado_final, r1, r2, r3)

# ==< Map e reduce >==
# reduce precisa ser importado do functools
from functools import reduce

# Devolve uma função que soma o delta na nota
def somar_nota(delta):
    def somar(nota):
        return nota + delta
    return somar

notas = [6.4, 7.2, 5.8, 8.4]

# map aplica a função em cada nota e cria uma lista nova sem mudar a original
notas_finais = map(somar_nota(1.5), notas)
notas_finais_2 = map(somar_nota(1.6), notas)
print(list(notas_finais))
print(list(notas_finais_2))

def somar(a, b):
    return a + b

# reduce junta todos os valores em um só, aqui soma todas as notas começando do 0
total = reduce(somar, notas, 0)
print(total)

# ==< Lambdas >==
alunos = [
    {'nome': 'Ana', 'nota': 7.2},
    {'nome': 'Breno', 'nota': 8.1},
    {'nome': 'Claudia', 'nota': 8.7},
    {'nome': 'Pedro', 'nota': 6.4},
    {'nome': 'Rafael', 'nota': 6.7},
]

# lambda é uma função de uma linha sem nome
aluno_aprovado = lambda aluno: aluno['nota'] >= 7
obter_nota = lambda aluno: aluno['nota']
somar = lambda a, b: a + b

# filter fica só com os aprovados, map pega as notas e reduce soma
alunos_aprovados = list(filter(aluno_aprovado, alunos))
notas_alunos_aprovados = list(map(obter_nota, alunos_aprovados))
total = reduce(somar, notas_alunos_aprovados, 0)

print(notas_alunos_aprovados)
print(total / len(alunos_aprovados))

# ==< List comprehension >==
alunos = [
    {'nome': 'Ana', 'nota': 7.2},
    {'nome': 'Breno', 'nota': 8.1},
    {'nome': 'Claudia', 'nota': 8.7},
    {'nome': 'Pedro', 'nota': 6.4},
    {'nome': 'Rafael', 'nota': 6.7},
]

somar = lambda a, b: a + b

# List comprehension faz o filter e o map dentro dos colchetes
alunos_aprovados = [aluno for aluno in alunos if aluno['nota'] >= 7]
notas_alunos_aprovados = [aluno['nota'] for aluno in alunos_aprovados]
total = reduce(somar, notas_alunos_aprovados, 0)

print(notas_alunos_aprovados)
print(total / len(alunos_aprovados))

# ==< Classes >==
# Classe é o molde, cada produto criado é um objeto
class Produto:
    # Construtor, roda quando o objeto é criado
    def __init__(self, nome, preco=1.99, desc=0.0):
        self.nome = nome
        self.__preco = preco # Dois sublinhados deixam o atributo privado
        self.desc = desc

    # property deixa ler o preço como se fosse um atributo
    @property
    def preco(self):
        return self.__preco

    # setter controla a alteração, só aceita preço maior que zero
    @preco.setter
    def preco(self, novo_preco):
        if novo_preco > 0:
            self.__preco = novo_preco

    # Preço com desconto calculado na hora
    @property
    def preco_final(self):
        return (1 - self.desc) * self.preco

p1 = Produto('Caneta', 5.99, 0.1)
p2 = Produto('Caderno', 12.99, 0.2)

p1.preco = 70
p2.preco = -1.99

print(p1.nome, p1.preco, p1.desc, p1.preco_final)
print(p2.nome, p2.preco, p2.desc, p2.preco_final)

# ==< Herança >==
class Carro:
    def __init__(self):
        self.__velocidade = 0

    @property
    def velocidade(self):
        return self.__velocidade

    def acelerar(self):
        self.__velocidade += 5
        return self.__velocidade

    def frear(self):
        self.__velocidade -= 5
        return self.__velocidade

# Uno herda tudo do Carro sem mudar nada
class Uno(Carro):
    pass

# Ferrari herda do Carro mas muda o jeito de acelerar
class Ferrari(Carro):
    def acelerar(self):
        super().acelerar() # super chama o acelerar da classe pai
        return super().acelerar()


c1 = Carro()
print(c1.acelerar())
print(c1.frear())

c2 = Uno()
print(c2.acelerar())
print(c2.frear())

c3 = Ferrari()
print(c3.acelerar())
print(c3.frear())

# ==< Membros de classe >==
class Contador:
    contador = 0

    # Método de instância, precisa de um objeto para ser chamado
    def inst(self):
        return 'Estou bem!'

    # Método de instância que muda o contador só desse objeto
    def inc_maluco(self):
        self.contador += 1
        return self.contador

    # Método de classe, recebe a classe e mexe no atributo dela
    @classmethod
    def inc(cls):
        cls.contador += 1
        return cls.contador

    @classmethod
    def dec(cls):
        cls.contador -= 1
        return cls.contador

    # Método estático, não usa a classe nem o objeto
    @staticmethod
    def mais_um(n):
        return n + 1

c1 = Contador()
print(c1.inst())

# inc_maluco cria um contador próprio no objeto, o da classe não muda
print(c1.inc_maluco())

# Tanto pela classe quanto pelo objeto o contador é o mesmo
print(Contador.inc())
print(Contador.dec())

print(Contador.mais_um(99))
