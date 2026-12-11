saldo=600
def caixa_eletronico():
    global saldo
    print("Bem vindo ao caixa eletrônico!")
    print("Escolha uma das opções abaixo:\n 1-saque \n 2-saldo \n 3-sair")
    while True:
        start=int(input("Digite a opção desejada: "))
        if start==1:
           quantia=float(input("Digite o valor que deseja sacar: "))
           if quantia>saldo or quantia<=0:
               print ('Saldo insuficiente!')
           else:
               print(f"Você fez um saque no valor de:{quantia}")
               saldo-=quantia
        elif start==2:
            print(f"Seu saldo atual é de:{saldo}")
        elif start==3:
            print("Obrigado por utilizar nosso caixa eletrônico!")
            break
        else:
            print("Opção inválida!")

        continuar=input("Deseja continuar? (S/N):").strip().upper()
        if continuar=="N":
            print("Obrigado por utilizar nosso caixa eletrônico!")
            break
caixa_eletronico()