fatorial = 1

numero = int(input('Digite um número para saber seu fatorial: '))

for i in range(1, numero+1):
    fatorial = fatorial *i

print(f'O fatorial do número {numero} é {fatorial}')

