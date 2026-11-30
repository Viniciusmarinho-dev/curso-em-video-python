primeiro_termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))
c = 0
while c < 10:
    print('{}'.format(primeiro_termo), end=' ')
    primeiro_termo = primeiro_termo + razao
    c = c + 1