valores = []
for c in range(0, 5):
    valor = int(input('Digite um valor: '))
    if c == 0:
        valores.append(valor)
        print(f'Adicionado ao final da lista')
    else:
        for pos, num in enumerate(valores):
            if valor < num:
                valores.insert(pos, valor)
                print(f'Adicionado na posição {pos} da lista')
                break
        else:
            valores.append(valor)
            print(f'Adicionado no final da lista')

print('-=' * 30)
print(f'Os valores digitados em ordem foram {valores}')

