matriz = [[], [], []]
for l in range(0, 3): # esse aqui é a linha, só para para a segunda linha dps de ter 3 números na coluna.
    for c in range(0, 3):# aqui é a coluna, para cada linha tem 3 numeros da coluna
        matriz[l].append(int(input(f'Digite o valor para [{l},{c}]: ')))

TotPares = 0
for l in matriz: # nesse caso l passa pegando cada sublista
    for n in l: # aqui pega cada elemento(numero) dentro da sublista
        if n % 2 == 0:
            TotPares = TotPares + n

Tot3Coluna = 0
for l in matriz: # aqui novamente pega cada sublista da lista composta
    Tot3Coluna = Tot3Coluna + l[2] # esse l[2] é o ultimo número da sublista que o l está

maior = max(matriz[1]) #matriz[1] é a segunda linha, que tambem é a segunda sublista.
print('-=' * 30)
for l in range(0, 3):
    print(' ')
    for c in range(0, 3):
        print(f'[{matriz[l][c]:^5}]', end='')
print(' ')
print('-=' * 30)
print(f'A soma dos valores pares é {TotPares}')
print(f'A soma dos valores da terceira coluna é {Tot3Coluna}')
print(f'O maior valor da segunda linha é {maior}')