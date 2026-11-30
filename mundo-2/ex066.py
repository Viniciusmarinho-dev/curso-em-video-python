somador = contador = 0
while True:
    n = int(input('Digite um número:[Digite 999 para parar] '))
    if n == 999:
        break
    somador = somador + n
    contador = contador + 1

print(f'A soma dos {contador} valor(es) foi {somador}!')