from random import randint
tupla_pc = () # eu posso colocar varios randint dentro do ()
for c in range(1, 6):
    computador =randint(0, 10)
    tupla_pc += (computador,)
    if c == 1:
        menor = computador
        maior = computador
    if computador < menor:
        menor = computador
    elif computador > maior:
        maior = computador

print(tupla_pc)
print(f'Maior número sorteado foi {maior}') # existe uma função max(tupla_pc) que faria a mesma coisa
print(f'Menor número sorteado foi {menor}') # existe uma função min(tupla_pc) que faria a mesma coisa