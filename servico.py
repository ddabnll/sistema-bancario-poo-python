from sqlite3 import Cursor
from dominio import Cliente, PessoaFisica, PessoaJuridica, Conta

class ClienteServico:
    def __init__(self, cursor: Cursor) -> None:
        self.cursor = cursor

    def filtrar_cliente(self, documento: str) -> int:
        if len(documento) == 11:
            self.cursor.execute("SELECT COUNT(*) AS total FROM pessoa_fisica WHERE cpf=?;", (documento,))
        else:
            self.cursor.execute("SELECT COUNT(*) AS total FROM pessoa_juridica WHERE cnpj=?;", (documento,))
        return self.cursor.fetchone()["total"]

    def _criar_cliente_base(self, email: str, telefone: str, status: str = "ativo") -> int:
        self.cursor.execute(
            "INSERT INTO cliente (email, telefone, status) VALUES (?,?,?);",
            (email, telefone, status),
        )
        return self.cursor.lastrowid or 0

    def criar_cliente(self, documento: str, dados: dict) -> None:
        """Recebe os dados já processados e insere no banco."""
        
        if len(documento) == 11:
            cliente = PessoaFisica(
                nome=dados["nome"], cpf=documento, renda_mensal=dados["renda_mensal"], 
                email=dados["email"], telefone=dados["telefone"], status="ativo"
            )
            cliente_id = self._criar_cliente_base(cliente.email, cliente.telefone, cliente.status)
            self.cursor.execute(
                "INSERT INTO pessoa_fisica (cliente_id, nome, cpf, renda_mensal) VALUES (?,?,?,?)",
                (cliente_id, cliente.nome, cliente.cpf, cliente.renda_mensal),
            )
        else:
            cliente = PessoaJuridica(
                nome_fantasia=dados["nome"], cnpj=documento, faturamento_anual=dados["faturamento_anual"], 
                email=dados["email"], telefone=dados["telefone"], status="ativo"
            )
            cliente_id = self._criar_cliente_base(cliente.email, cliente.telefone, cliente.status)
            self.cursor.execute(
                "INSERT INTO pessoa_juridica (cliente_id, nome_fantasia, cnpj, faturamento_anual) VALUES (?,?,?,?)",
                (cliente_id, cliente.nome_fantasia, cliente.cnpj, cliente.faturamento_anual),
            )

    def listar_clientes(self) -> None:
        self.cursor.execute("SELECT * FROM pessoa_fisica pf INNER JOIN cliente c ON c.id = pf.cliente_id;")
        clientes = self.cursor.fetchall()
        self.cursor.execute("SELECT * FROM pessoa_juridica pj INNER JOIN cliente c ON c.id = pj.cliente_id;")
        clientes += self.cursor.fetchall()

        if not clientes:
            print("\n@@@ Não existem clientes cadastrados! @@@")
            return

        for cliente in clientes:
            print(self._apresentar_dados(dados_cliente=dict(cliente)))

    def _apresentar_dados(self, dados_cliente: dict[str, str | int]) -> str:
        if "cpf" in dados_cliente:
            return str(PessoaFisica.converter_objeto_bd(objeto_db=dados_cliente))
        return str(PessoaJuridica.converter_objeto_bd(objeto_db=dados_cliente))
    
class ContaServico:
    def __init__(self, cursor: Cursor) -> None:
        self.cursor = cursor

    def criar_conta(self, cliente_id: int) -> None:
        # Pega a quantidade de contas para gerar um número sequencial
        self.cursor.execute("SELECT COUNT(*) AS total FROM conta;")
        total_contas = self.cursor.fetchone()["total"]
        numero_conta = str(total_contas + 1).zfill(4) # Ex: 0001, 0002...

        self.cursor.execute(
            "INSERT INTO conta (numero, cliente_id) VALUES (?, ?);",
            (numero_conta, cliente_id),
        )
        print(f"\n=== Conta {numero_conta} (Agência: 0001) criada com sucesso! ===")

    def buscar_conta(self, numero: str) -> dict | None:
        self.cursor.execute("SELECT * FROM conta WHERE numero=?;", (numero,))
        conta_db = self.cursor.fetchone()
        return dict(conta_db) if conta_db else None

    def realizar_transacao(self, numero_conta: str, tipo: str, valor: float) -> bool:
        conta_db = self.buscar_conta(numero_conta)
        if not conta_db:
            print("\n@@@ Conta não encontrada! @@@")
            return False

        conta = Conta(
            numero=conta_db["numero"], 
            cliente_id=conta_db["cliente_id"], 
            saldo=conta_db["saldo"]
        )

        sucesso = False
        if tipo == "Depósito":
            sucesso = conta.depositar(valor)
        elif tipo == "Saque":
            sucesso = conta.sacar(valor)

        if sucesso:
            # Atualiza o saldo no banco
            self.cursor.execute(
                "UPDATE conta SET saldo=? WHERE id=?;", (conta.saldo, conta_db["id"])
            )
            # Registra no histórico de transações
            self.cursor.execute(
                "INSERT INTO transacao (conta_id, tipo, valor) VALUES (?, ?, ?);",
                (conta_db["id"], tipo, valor)
            )
            print(f"\n=== {tipo} de R$ {valor:.2f} realizado com sucesso! Novo saldo: R$ {conta.saldo:.2f} ===")
            return True
        else:
            print("\n@@@ Transação falhou! Verifique o valor ou seu saldo. @@@")
            return False

    def exibir_extrato(self, numero_conta: str) -> None:
        conta_db = self.buscar_conta(numero_conta)
        if not conta_db:
            print("\n@@@ Conta não encontrada! @@@")
            return

        self.cursor.execute("SELECT tipo, valor, data_hora FROM transacao WHERE conta_id=?;", (conta_db["id"],))
        transacoes = self.cursor.fetchall()

        print("\n================ EXTRATO ================")
        if not transacoes:
            print("Não foram realizadas movimentações.")
        else:
            for t in transacoes:
                print(f"{t['data_hora']} - {t['tipo']}:\t R$ {t['valor']:.2f}")
        print(f"\nSaldo atual:\t\t R$ {conta_db['saldo']:.2f}")
        print("=========================================")