#CALCULADORA COM WHILE

while True:
    n1 = input('Digite um número: ')
    n2 = input('Digite outro número: ')
    operador = input('Digite o operador (+-/*): ')

    n1_float = 0 
    n2_float = 0 

    try: 
        n1_float = float(n1)
        n2_float = float(n2)
        
    except:
        print('Um ou ambos os números digitados são inválidos')
        continue

    operadores_permitidos = '+-/*'

    if operador not in operadores_permitidos:
        print('Operador inválido.')
        continue

    if len(operador) > 1:
        print('Digite apenas um operador.')
        continue


    print('Realizando conta...')
    if operador == '+':
        print(n1_float + n2_float)
    elif operador == '-':
        print(n1_float - n2_float)
    elif operador == '/':
        if n2_float == 0:
            print('Não é possível dividir por zero')
            continue
        print(n1_float / n2_float)
    elif operador == '*':
        print(n1_float * n2_float)

    sair = input('Digite [S] para sair: ').upper().startswith('s')
    

    if sair:
        break