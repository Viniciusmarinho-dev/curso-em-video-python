expressao = input('Digite uma expressão: ')
pilha = []
for s in expressao: #vai percorrer todas as letras da expressão
    if s == '(': # se chegar em um (
        pilha.append('(') # vai ser adicionado em uma lista
    elif s == ')': # se chegar em )
        if len(pilha) > 0:  #vai verificar se a lista está vazia ou nao, nesse caso verifica se esta com algum (
            pilha.pop() #SE ESTIVER COM ALGUM ( VAI REMOVER
        else: #SE A LISTA ESTIVER VAZIA
            pilha.append(')') # VAI ADICIONAR UM )
            break #PARA O PROGRAMA JA QUE CONCLUIU SEU OBJETIVO
if len(pilha) == 0: #AQUI SE A LISTA ESTIVER ZERADA, QUER DIZER QUE ESTÁ CORRETA A EXPRESSAO
    print('Sua expressão está valida!') #OU SEJA NUMERO DE ( MESMO QUE )
else: #SE A LISTA ESTIVER COM ALGUM NÚMERO NELA
    print('Sua expressão está errada!') #QUER DIZER QUE TEM MAIS ) DO QUE (, EXPRESSÃO ERRADA!