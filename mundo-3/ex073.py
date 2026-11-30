brasileirao = ('Palmeiras', 'Flamengo', 'Athletico-PR', 'Fluminense',
               'Cruzeiro', 'Bahia', 'Bragantino', 'Atletico-MG',
               'Corinthians', 'Coritiba', 'Botafogo', 'Vitoria',
               'São Paulo', 'Santos', 'Grêmio', 'Internacional',
               'Mirassol', 'Remo', 'Vasco', 'Chapecoense')

print('-=' * 15)
print(f'Lista de times do brasileirão: {brasileirao}')
print('-=' * 15)
print(f'Os 5 primeiros colocados: {brasileirao[0:5]}')
print('-=' * 15)
print(f'Os 4 ultimos colocados: {brasileirao[-4:]}')
print('-=' * 15)
print(f'Times em ordem alfabética: {sorted(brasileirao)}')
print('-=' * 15)
print(f'A chapecoense está na {brasileirao.index("Chapecoense") + 1}ª posição')