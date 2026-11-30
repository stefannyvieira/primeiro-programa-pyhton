#Mensagem de boas-vindas
print("=== Meu Primeiro Programa ===")

#variável com uma mensagem
mensagem = "Olá Mundo!"
numero = 10
print(mensagem, numero)

#solicitando o nome do usuário
nome = input("Digite seu nome: ")

#Exibindo saudação personalizada
print("Bem vindo(a),", nome, "! \n")
print("Você acabou de escrever seu primeiro programa Python!")

#Calculadora simples

print("\n Calculadora simples")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2

print(f"Soma: {num1} + {num2} = {soma}")
print(f"Subtração: {num1} - {num2} = {subtracao}")
print(f"Multiplicação: {num1} * {num2} = {multiplicacao}")
print(f"Divisão: {num1} / {num2} = {divisao}")

#f strings
idade = int(input("Digite sua idade: "))
cidade = input("Qual é a sua cidade?: ")
curso = input("Digite seu curso: ")

print(f"Olá {nome}, Você tem {idade} anos, seu curso é {curso} e sua cidade é {cidade}.\n Em dez anos você terá {idade + 10}. \nSeja bem-vindo(a)!")

#Loop infinito e break
while True:
    senha = input("Digite a senha: ")
    if senha == "python123":
        print("Acesso liberado!")
        break
    else:
        print("Senha incorreta. Tente novamente.")

#Loop finito 1 a 5- contador -
contador = 1
while contador <= 5:
    print(f"Contagem: {contador}")
    contador += 1
    print("Fim do loop!")

    