menu = """
========== MENU ==========

[1] Depositar
[2] Sacar
[3] Extrato
[4] Criar Usuário
[5] Criar conta bancária
[6] Sair

=> """

LIMITE_SAQUES = 3
AGENCIA = "0001"

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
usuarios = []
contas = []


def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito realizado no valor de: R$ {valor: .2f}\n"
        print("\n=== Depósito realizado com sucesso! ===")
    else:
        print("Operação falhou! O valor informado é inválido.")
    return saldo, extrato


def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")
        
    elif excedeu_limite:
        print("Operação falhou! O valor do saque excedeu o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque realizado no valor de: R$ {valor: .2f}\n"
        numero_saques += 1
        print("\n=== Saque realizado com sucesso! ===")

    else:
        print("A operação falhou! Valor digitado inválido.")

    return saldo, extrato, numero_saques


def exibir_extrato(saldo, /, *, extrato):
    print("\n==================== EXTRATO ====================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo:\tR$ {saldo: .2f}")
    print("===================================================")


def criar_usuario(usuarios):
    cpf = input("Informe o seu CPF (somente números): ")

    usuario_existente = any(usuario["cpf"] == cpf for usuario in usuarios)

    if usuario_existente:
        print("Já existe um usuário com este CPF!")
        return
    
    nome = input("Informe seu nome completo: ")
    data_nascimento = input("Informe a sua data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o seu endereço (logradouro, número - bairro - cidade/UF): ")

    novo_usuario = {
        "nome": nome,
        "data_nascimento": data_nascimento,
        "cpf": cpf,
        "endereco": endereco
    }

    usuarios.append(novo_usuario)
    print("=== Usuário criado com sucesso! ===")


def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF do usuário (somente números): ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n=== Conta criada com sucesso! ===")
        return {
            "agencia": agencia,
            "numero_conta": numero_conta,
            "usuario": usuario
        }
    
    print("\nUsuário não encontrado. Crie um usuário antes de criar a conta.")


def filtrar_usuario(cpf, usuarios):
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            return usuario
    return None



while True:

    opcao = input(menu)

    if opcao == "1":
        valor = float(input("Informe o valor de depósito: "))
        saldo, extrato = depositar(saldo, valor, extrato)


    elif opcao == "2":
        valor = float(input("Informe o valor de saque: "))

        saldo, extrato, numero_saques = sacar(
            saldo = saldo,
            valor = valor,
            extrato = extrato,
            limite = limite,
            numero_saques = numero_saques,
            limite_saques = LIMITE_SAQUES
        )


    elif opcao == "3":
        exibir_extrato(saldo, extrato = extrato)


    elif opcao == "4":
        criar_usuario(usuarios)


    elif opcao == "5":
        numero_conta = len(contas) + 1
        conta = criar_conta(AGENCIA, numero_conta, usuarios)

        if conta:
            contas.append(conta) 


    elif opcao == "6":
        print("Saindo da operação. Obrigado por ultilizar nosso sistema bancário!")
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")