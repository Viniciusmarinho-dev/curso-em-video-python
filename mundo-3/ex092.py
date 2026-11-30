from datetime import  datetime
pessoa = {}

pessoa['nome'] = str(input('Nome: '))
ano_nasc = int(input('Ano de nascimento: '))
pessoa['idade'] =  datetime.now().year - ano_nasc
pessoa['ctps'] = int(input('Carteira de trabalho (0 nao tem): '))
if pessoa['ctps'] != 0:
    pessoa['ano_contrato'] = int(input('Ano de contratação: '))
    pessoa['salario'] = float(input('Salario: R$'))
    anos_trabalhado = datetime.now().year - pessoa['ano_contrato']
    pessoa['aposentadoria'] = 35 - anos_trabalhado + pessoa['idade']
print('-=' * 30)

for k, v in pessoa.items():
    print(f'{k} tem o valor {v}')