def leiaint(numero):
    while True:
        n = str(input(numero))
        if n.isnumeric():
            n = int(n)
            return n
        else:
            print('\033[0;31mERRO!Digite um número inteiro válido.\033[m')



#Programa Principal
n = leiaint('Digite um número: ')
print(f'Você acabou de digitar o numero {n}.')