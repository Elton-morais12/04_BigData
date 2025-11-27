# # Verifica a maior idade 
# idade = int(input('Informe a sua idade:'))

# if idade >= 18:
#     print('Você é maior de idade')
# else:
#     print('Você é menor de idade')    


# Testando mais condições 
# Teste de pontos

# pontos = int(input('Quantos pontos? '))

# if pontos >= 100:
#     print('Nível máximo! ')
# elif pontos >= 50:
#     print('Nível Bom')
# elif pontos >=25:
#     print('Pontuação ruim')
# else:
    # print('Pontuação Baixa')    


# Verificação de login
# usuario = input('informe o usuario: ').lower()
# senha = input('Digite a senha: ')

# print(usuario)

# if usuario == 'admin' and senha == '1234':
#     print('O pai ta on')
# else:
#     print('Ops! Usuario ou senha incorreto')

# Condição para brinde
# compra = float(input('Valor da compra '))
# cliente_frequente = input('cliente frequente? [S/N]').lower()

# if compra >= 1000 or cliente_frequente == 's':
#     print('voce tem direito a brinde')
# else:
#     print('Sem Brinde!')

# nota = float(input('Informe a nota: '))
# ferquencia = float(input('Informe a frequência: '))

# if nota >= 7:
#     if frequencia >= 75:
#         print('APROVADO')
#     else:
#         print('Boa nota, mas reprovado por falta')
# else:
#     print('Reprovado por nota! ')        

# verificação automatica liberação de um pedido

# quantidade = float(input(' Qual a quantidade dísponivel em estoque? '))
# solicitado = float(input('Quantos produtos? '))
# peso = float(input('Qual peso total?'))

# if solicitado <= quantidade and peso <= 50:
#     print('seu pedido esta sendo separado')
# else:
#     print('o pedido nao pode ser enviado')