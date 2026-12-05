# vamos fazer um for onde o usuario vai dizer 
# numero inicial e o final, o passo sera sempre 4

# quando o inicio for maior que o final a comando ja esta finalizado
# quando o inicio for menor que o final o loop vai contar ate o final de acordo com o passo
#  exemplo ( 5 , 1,5, 2) onde 5 e o inicio e o 1,5 o fim 2 o passo , logo se tem (inicio,fim,passo)

numero_inicial = int(input("numero inicial:"))
numero_final = int(input("numero final:"))

for i in range (numero_inicial,numero_final,4):
    print(i)
    
if numero_inicial < numero_final:
    for i in range ( numero_inicial,numero_final,4):
        print(i)
    
else:
    for i in range (numero_final,numero_final,-4):
        print (i)
        
# imprima de 1 a 100 substitua mútiplos de 3 
# por "Fizz" e de 5 "Buzz" e ambos por "FizzBuzz".

