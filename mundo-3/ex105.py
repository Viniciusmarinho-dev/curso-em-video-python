def notas(* num, sit=False):
    """
    -> Função para analisar notas e situações de varios alunos.
    :param num: quantidade de notas
    :param sit: valor opcional, indicando se deve ou não adicionar a situação.
    :return: dicionario com varias informaçoes sobre uma situação da turma.
    """
    notas = {}
    notas['total'] = len(num)
    notas['maior'] = max(num)
    notas['menor'] = min(num)
    notas['media'] = sum(num)/ len(num)
    if sit:
        if notas['media'] >= 7:
            notas['situaçao'] = 'BOA'
        elif notas['media'] >= 5:
            notas['situaçao'] = 'RAZOÁVEL'
        else:
            notas['situaçao'] = 'RUIM'
    return notas


#Programa Principal
resp = notas(5.5, 9.5, 10, 6.5, sit=True)
print(resp)