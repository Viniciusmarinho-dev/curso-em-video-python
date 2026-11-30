from random import sample
aluno1 = input('Digite o nome do primeiro aluno: ')
aluno2 = input('Digite o nome do segundo aluno: ')
aluno3 = input('Digite o nome do terceiro aluno: ')
aluno4 = input('Digite o nome do quarto aluno: ')
lista = [aluno1, aluno2, aluno3, aluno4]
ordem = sample(lista, 4)
print('A ordem de apresentaçao:'
      '\n[1]{}, [2]{}, [3]{}, [4]{}'.format(ordem[0], ordem[1], ordem[2], ordem[3]))