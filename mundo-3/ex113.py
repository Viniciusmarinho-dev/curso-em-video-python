def leiaint(numero):
    while True:
        try:
            numero = int(input(numero))
        except KeyboardInterrupt:
            print('\n\033[0;31mO usuário preferiu não digitar esse número.\033[m')
            return 0
        except:
            print('\033[0;31mERRO!Por favor, digite um número inteiro válido.\033[m')
        else:
            return numero


def leiafloat(num):
    while True:
        try:
            num = float(input(num))
        except KeyboardInterrupt:
            print('\n\033[0;31mO usuario preferiu não digitar esse número.\033[m')
            return 0
        except:
            print('\033[0;31mERRO!Por favor, digite um número real válido.\033[m')
        else:
            return num



#Programa Principal
n1 = leiaint('Digite um Inteiro: ')
n2 = leiafloat('Digite um Real: ')
print(f'O valor inteiro digitado foi {n1} e o real foi {n2}')