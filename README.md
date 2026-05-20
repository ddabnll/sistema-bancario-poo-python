# Sistema Bancário Otimizado com POO, SQLite e Arquitetura em Camadas

## 📝 Descrição do Projeto
Este projeto consiste em um **Sistema Bancário robusto** desenvolvido em Python. Ele foi estruturado aplicando os conceitos pilares da **Programação Orientada a Objetos (POO)** — como Herança, Encapsulamento e Polimorfismo — integrando uma camada de persistência de dados relacional utilizando o banco de dados **SQLite**.

A arquitetura foi refinada para seguir o princípio de **Separação de Responsabilidades (Separation of Concerns)**, isolando as regras de negócio, o domínio da aplicação, o acesso ao banco de dados e a interface de linha de comando (CLI).

---

## 🚀 Funcionalidades
- **Gestão de Clientes:**
  - Cadastro diferenciado para **Pessoa Física (CPF)** e **Pessoa Jurídica (CNPJ)**.
  - Validação básica de duplicidade de documentos antes do preenchimento de dados adicionais.
- **Gestão de Contas:**
  - Abertura de contas bancárias vinculadas ao ID único do cliente.
  - Geração automática e sequencial do número da conta.
- **Operações Financeiras:**
  - Depósitos e saques com validação de saldo e regras de negócio diretamente encapsuladas nos objetos de domínio.
  - Registro automático de log de transações no banco de dados.
  - Emissão de **Extrato Bancário** detalhado com data, hora, tipo de movimentação e saldo consolidado.

---

## 🏗️ Estrutura do Projeto e Arquitetura
O projeto está dividido em módulos bem definidos, facilitando a manutenção e futuras migrações para ambientes Web ou APIs:

- `main.py`: Camada de Apresentação (Interface CLI). Responsável pela interação direta com o usuário (inputs e outputs).
- `servico.py`: Camada de Aplicação/Serviço. Centraliza as regras de negócio e coordena as chamadas ao banco de dados.
- `dominio.py`: Camada de Domínio. Contém as entidades de negócio (Cliente, PessoaFisica, PessoaJuridica, Conta, Transacao) mapeadas utilizando dataclasses e Type Hinting.
- `bd.py`: Camada de Infraestrutura. Responsável pela inicialização das tabelas relacionais e gerenciamento da conexão com o SQLite.

---

## 🛠️ Tecnologias Utilizadas
- **Python 3.10+** (Uso de recursos modernos como match/case e Type Hinting)
- **SQLite3** (Persistência de dados leve e eficiente)
- **Dataclasses** (Otimização da escrita de classes de dados)
- **Git/GitHub** (Controle de versão)

---

## ⚙️ Como Executar o Projeto

### Pré-requisitos
Ter o Python 3 instalado em sua máquina. Nenhuma biblioteca externa é necessária, pois o projeto utiliza apenas módulos nativos da linguagem.

### Passo a Passo
1. Clone este repositório para a sua máquina usando o comando: git clone URL_DO_SEU_REPOSITORIO
2. Navegue até a pasta do projeto usando o comando: cd NOME_DO_REPOSITORIO
3. Execute o arquivo principal da aplicação com o comando: python main.py

*Nota: Ao iniciar a aplicação pela primeira vez, o arquivo de banco de dados db.sqlite será criado automaticamente na raiz do projeto.*

---

## 📄 Licença
Este projeto está sob a licença MIT.

---

Desenvolvido com 💙 por [Daniel de Andrade Bonilla](https://github.com/ddabnll) 👋 Entre em contato!