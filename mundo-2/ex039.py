from datetime import date
ano_atual = date.today().year
ano_nascimento = int(input('Informe o ano do seu nascimento: '))
alistamento = 18
idade = ano_atual - ano_nascimento
sexo = input('Informe o sexo [M/F]: ').upper()
if sexo == 'M':
    if idade < alistamento:
        print('Você ainda vai ter que se alistar no serviço militar')
        print('Falta {} ano(s), para você se alistar.'.format(alistamento - idade))
        print('Seu alistamento será em {}'.format(ano_atual + (alistamento - idade)))
    elif idade == alistamento:
        print('Está na hora de se alistar')
    else:
        print('Já passou da hora de você se alistar!')
        print('Ja passou {} ano(s) que você deveria ter se alistado.'.format(idade - alistamento))
        print('Você deveria ter se alistado em {}'.format(ano_atual - (idade - alistamento)))
elif sexo == 'F':
    print('Você não precisa fazer o alistamento obrigatorio!')
