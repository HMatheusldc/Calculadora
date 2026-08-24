def calculo(): 
    valor1 = float(input('Digite o Primeiro valor para a Soma:'))
    valor2 = float(input('Digite o Segundo valor para a Soma:'))
    return valor1, valor2

def Calculadora():
    valor1, valor2 = calculo()
    while True:
        print('''Escolha a operação para realizar:
    1=Soma
    2=Subtração
    3=Multiplicação
    4=Divisão
    5=Novo Valores
    6=Sair''')
        Operação = int(input('Digite o número da operação desejada: '))

        if Operação == 1:
            resultado = valor1 + valor2
            print('O resultado da soma é:', resultado)

        elif Operação == 2:
            resultado = valor1 - valor2
            print('Resultado da subtração é:', resultado)

        elif Operação == 3:
            resultado = valor1 * valor2
            print('Resultado da multiplicação é:', resultado)

        elif Operação == 4:
            if valor2 ==0:
                print('Não é possível dividir por zero!') 
            else:
                resultado = valor1 / valor2
                print('Resultado da divisão é:', resultado)
        elif Operação == 5:
            valor1, valor2 = calculo()

        elif Operação == 6:
            print('Encerrando a calculadora...')
            break
        elif Operação < 1 or Operação > 6:
            print('        Opção invalida!')

Calculadora()
