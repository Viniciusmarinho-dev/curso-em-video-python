salario = float(input('Qual é o salario do funcionario: R$'))
novo_salario = salario + (salario * 15 / 100)
print('O novo salário do funcionário com 15% de aumento fica: R${:.2f}'.format(novo_salario))