import sqlite3
import textwrap

from bd import criar_bd, criar_conexao
from servico import ClienteServico, ContaServico  # Importe o ContaServico

def menu():
    menu = """\n
    ================ MENU ================
    [1]\tNovo cliente
    [2]\tListar clientes
    [3]\tNova conta
    [4]\tDepositar
    [5]\tSacar
    [6]\tExtrato
    [0]\tSair
    => """
    return input(textwrap.dedent(menu))

def coletar_dados_cliente(documento: str):
    if len(documento) == 11:
        nome = input("Informe o nome completo: ")
        renda_mensal = float(input("Informe sua renda mensal: "))
        email = input("Informe seu email: ")
        telefone = input("Informe seu telefone: ")
        return {"nome": nome, "renda_mensal": renda_mensal, "email": email, "telefone": telefone}
    else:
        nome = input("Informe o nome fantasia: ")
        faturamento_anual = float(input("Informe seu faturamento anual: "))
        email = input("Informe seu email: ")
        telefone = input("Informe seu telefone: ")
        return {"nome": nome, "faturamento_anual": faturamento_anual, "email": email, "telefone": telefone}

def main():
    conexao = criar_conexao()
    cursor = conexao.cursor()
    cursor.row_factory = sqlite3.Row

    criar_bd(cursor=cursor)
    cliente_servico = ClienteServico(cursor=cursor)
    conta_servico = ContaServico(cursor=cursor) # Inicializa o serviço de conta

    while True:
        match menu():
            case "1":
                documento = input("Informe o documento (CPF/CNPJ apenas números): ")
                if cliente_servico.filtrar_cliente(documento):
                    print("\n@@@ Já existe cliente com esse documento (CPF/CNPJ)! @@@")
                    continue
                
                dados = coletar_dados_cliente(documento)
                try:
                    cliente_servico.criar_cliente(documento=documento, dados=dados)
                    conexao.commit()
                    print("\n=== Cliente criado com sucesso! ===")
                except Exception as e:
                    print(f"\n@@@ Erro ao criar cliente: {e} @@@")
                    conexao.rollback()
                    
            case "2":
                cliente_servico.listar_clientes()
                
            case "3":
                documento = input("Informe o documento do cliente (CPF/CNPJ): ")
                # Aqui buscaríamos o cliente_id pelo documento. Para simplificar no projeto, 
                # vamos pedir o ID do cliente diretamente ou você pode implementar uma busca!
                cliente_id = int(input("Informe o ID numérico do cliente (veja na listagem): "))
                conta_servico.criar_conta(cliente_id=cliente_id)
                conexao.commit()

            case "4":
                numero_conta = input("Informe o número da conta: ")
                valor = float(input("Informe o valor do depósito: R$ "))
                conta_servico.realizar_transacao(numero_conta, "Depósito", valor)
                conexao.commit()

            case "5":
                numero_conta = input("Informe o número da conta: ")
                valor = float(input("Informe o valor do saque: R$ "))
                conta_servico.realizar_transacao(numero_conta, "Saque", valor)
                conexao.commit()

            case "6":
                numero_conta = input("Informe o número da conta: ")
                conta_servico.exibir_extrato(numero_conta)

            case "0":
                break
            case _:
                print("\n@@@ Operação inválida, por favor selecione novamente. @@@")

    conexao.close()

if __name__ == "__main__":
    main()