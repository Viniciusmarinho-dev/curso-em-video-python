
sexo = input('Informe seu sexo: ').upper().strip()

while sexo != 'M' and sexo != 'F':
    sexo = input('Dados invalidos, Digite seu sexo: ').upper().strip()

if sexo == 'M':
    print('Sexo masculino registrado com sucesso')
elif sexo == 'F':
    print('Sexo feminino registrado com sucesso')