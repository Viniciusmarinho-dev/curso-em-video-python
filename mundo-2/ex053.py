frase = str(input('Digite uma frase: ')).upper()
frase = frase.replace(' ', '')
frase_invertida = frase[::-1].upper()


if frase_invertida == frase:
    print('É um palindromo')
else:
    print('Não é um palindromo')

# OUTRA FORMA
# frase = str(input('Digite uma frase: ')).strip().upper()   <- aqui le a frase, o strip tira os espaços do final da frase, e o upper deixa em maiusculo
# palavra = frase.split()  aqui a funçao split serve para criar uma lista com cada palavra
# junto = ''.join(palavras) <- aqui o join serve para juntar as palavras separadas e o ''. seria o "espaço" entre as palavras
# inverso = '' <- aqui apenas criou uma variavel que vai guardar a frase invertida.
# for letra in range(len(junto) - 1, -1, -1): <- o len ele ler quantas letras tem o que ta na variavel junto, e o -1 é pq começa em 0, o segundo -1 é pq vai ate o 0 e o ultimo -1 é para ir de traz para frente
#     inverso = inverso + junto[letra] <- aqui a variavel inverto vai receber a frase que esta em junto, porem como ficou em letra, que é a variavel da repetiçao for que guarda o inverso
# if inverso == junto:
#    print('Temos um palindromo')
# else:
#     print('A frase digitada não é um palindromo')
