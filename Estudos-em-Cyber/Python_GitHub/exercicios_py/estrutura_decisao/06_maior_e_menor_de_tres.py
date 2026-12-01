num1 = int(input("Digite um número: "))
num2 = int(input("Digite o segundo número: "))
num3 = int(input("Digite o terceiro número: "))

if num1 >= num2 and num1 >= num3:
    maior = num1
if num2 >= num1 and num2 >= num3:
    maior = num2
if num3 >= num1 and num3 >= num2:
    maior = num3

if num1 <= num2 and num1 <= num3:
    menor = num1
if num2 <= num1 and num2 <= num3:
    menor = num2
if num3 <= num1 and num3 <= num2:
    menor = num3

print(f"Maior número é o {maior}. O menor número é o {menor}. ")

# O programa pede 3 números para o usuário e imprime o maior e o menor entre eles...