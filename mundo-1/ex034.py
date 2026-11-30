salario_funcionario = float(input('Digite o sálario do funcionario:R$ '))
if salario_funcionario > 1250:
    aumento = salario_funcionario * 10 / 100 #Calcula somente os 10%
    novo_salario = salario_funcionario + aumento #Aqui ja altera o salario com o aumento dos 10%
else:
    aumento = salario_funcionario * 15 / 100
    novo_salario = salario_funcionario + aumento
print('O salario do funcionario era {:.2f}, com o aumento de {:.2f}'
      '\nficou {:.2f}'.format(salario_funcionario, aumento, novo_salario))