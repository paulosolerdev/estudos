"""
Exercício 3.3

Nota: Este exercício deve ser feito usando-se apenas as instruções e os
outros recursos que aprendemos até agora.

1. Escreva uma função que desenhe uma grade como a seguinte:
    + - - - - + - - - - +
    |         |         |
    |         |         |
    |         |         |
    |         |         |
    + - - - - + - - - - +
    |         |         |
    |         |         |
    |         |         |
    |         |         |
    + - - - - + - - - - +

Dica: para exibir mais de um valor em uma linha, podemos usar uma
sequência de valores separados por vírgula:

print('+', '-')

Por padrão, print avança para a linha seguinte, mas podemos ignorar esse
comportamento e inserir um espaço no fim, desta forma: 

print('+', end=' ')
print('-')

A saída dessas instruções é + -. Uma instrução print sem argumento termina
a linha atual e vai para a próxima linha.

"""

# def draw_line():
#     print('+ - - - - + - - - - +')
#     print('|         |         |')
#     print('|         |         |')
#     print('|         |         |')
#     print('|         |         |')
#     print('+ - - - - + - - - - +')
#     print('|         |         |')
#     print('|         |         |')
#     print('|         |         |')
#     print('|         |         |')
#     print('+ - - - - + - - - - +')

# draw_line()


# 2. Escreva uma função que desenhe uma grade semelhante com quatro linhas
# e quatro colunas.

# def draw_grid():
#     print('+ - - - - + - - - - + - - - - + - - - - +')
#     print('|         |         |         |         |')
#     print('|         |         |         |         |')
#     print('|         |         |         |         |')
#     print('|         |         |         |         |')
#     print('+ - - - - + - - - - + - - - - + - - - - +')
#     print('|         |         |         |         |')
#     print('|         |         |         |         |')
#     print('|         |         |         |         |')
#     print('|         |         |         |         |')
#     print('+ - - - - + - - - - + - - - - + - - - - +')
#     print('|         |         |         |         |')
#     print('|         |         |         |         |')
#     print('|         |         |         |         |')
#     print('|         |         |         |         |')
#     print('+ - - - - + - - - - + - - - - + - - - - +')

# draw_grid()



# 1.1 Agora vamos fazer o exercício 1 novamente, simplificando o código,
# usando funções e repetições para não precisar fazer tudo manualmente

# Isso é o mais simples? Sim, mas poderia ser mais flexível com parâmetros
# Então faça uma versão mais flexível

def draw_grid_flexible(rows, cols):
    for i in range(rows):
        print('+ - - - - ' * cols + '+')
        for j in range(4):
            print('|         ' * cols + '|')
    print('+ - - - - ' * cols + '+')




# 2.2 Agora vamos fazer o exercício 2 novamente, simplificando o código,
# usando funções e repetições para não precisar fazer tudo manualmente

# Isso é o mais simples? Sim, mas poderia ser mais flexível com parâmetros
# Então faça uma versão mais flexível

# def draw_grid_flexible_2(rows, cols):
#     for i in range(rows):
#         print('+ - - - - ' * cols + '+')
#         for j in range(4):
#             print('|         ' * cols + '|')
#     print('+ - - - - ' * cols + '+')

# draw_grid_flexible_2(4, 4)


# E se quisermos apenas 1, o padrão já está feito.

draw_grid_flexible(1, 1)
draw_grid_flexible(2, 2)
draw_grid_flexible(3, 3)
draw_grid_flexible(4, 4)
