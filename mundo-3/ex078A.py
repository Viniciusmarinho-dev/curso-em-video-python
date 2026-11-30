valores = []
pos_maior = []
pos_menor = []
for c in range(0, 5):
    valores.append(int(input(f'Digite um valor na posição[{c}]: ')))

for posicao, valor in enumerate(valores):
    if posicao == 0:
        maior = menor = valor
    else:
        if valor > maior:
            maior = valor

        elif valor < menor:
            menor = valor

print('=-' * 30)
print(valores)

for pos, num  in enumerate(valores):
    if num == menor:
        pos_menor.append(pos)
    if num == maior:
        pos_maior.append(pos)

print(f'O menor valor digitado foi {menor} na posição {pos_menor}')
print(f'O maior valor digitado foi {maior} na posição {pos_maior}')