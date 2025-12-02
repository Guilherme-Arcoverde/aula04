print("escolhas\n")
print("1 - escolha um número par ou impar: ")
print("2 - escolha dois números para comparar: ")
print("3 - escolha um número para saber o dobro: ")
op = input("Escolha opção 1, 2 ou 3: ")
match op:
    case "1":
        print ("digite um número inteiro")
        numero1 = int(input("digite o número: "))
        if numero1%2==0:
            print(f"{numero1} é par")
        else: 
            print(f"{numero1} é impar")    
    case "2":
         print ("entre dois numeros: ")
         x= int(input("valor 1: "))
         y= int(input("valor 2: "))
         if x > y:
            print(f"{x} é maior que {y}")
         elif x < y:
            print (f"{x} é menor que {y}")
         else:
            
            print (f"{x} é igual a {y}")   
    case "3":
        print("digite o número")
        num = int(input("numero ") )
        print(f" o dobro de num é {num*2}") 
    case _:       
        print("opção inválida")