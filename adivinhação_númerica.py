import random

print ("Seja muito bem vindo ao adivinhação númerica do Victor")
choice_number = input("Digite o número teto do desafio: ")

if choice_number.isdigit():
     choice_number= int(choice_number)
else:
     print("Erro: Valor informado não é númerico. Favor execute novamente e informe um número!")
     quit()

random_number = random.randint(0,choice_number)

n_choices = 0
tentativas = 0

while True:
     answer_user = input("Adivinhe o número: ")

     if answer_user.isdigit() :
        answer_user = int(answer_user)
     else:
       print("Erro: Valor informado não é númerico. Favor execute novamente e informe um número!")
       continue

     tentativas= tentativas + 1
     n_choices = n_choices + 1
     if answer_user == random_number:
         print("Acertou!")
         break
     elif answer_user > random_number:
         print("Chutou alto, o número randomico é menor que isso... ")
     else:
          print("Chutou baixo, o número randomico é maior que isso... ")
     print("O Número de tentativas:" + str(n_choices))

     if tentativas >= 5 :
      print("Acabou as suas tentativas... Tente novamente!")
      quit()
  
     
