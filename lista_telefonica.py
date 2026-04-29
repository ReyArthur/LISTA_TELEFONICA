# arquivo: lista_telefonica.py

from arraylist import ArrayList


class Contato:
    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone

    def exibir(self):
        print(f"Nome: {self.nome} | Telefone: {self.telefone}")


class ListaTelefonica:
    def __init__(self):
        self.contatos = ArrayList()  # usando ArrayList importado

    # Adicionar contato
    def adicionar(self, nome, telefone):
        contato = Contato(nome, telefone)
        self.contatos.add(contato)
        print("Contato adicionado com sucesso!")

    # Listar contatos
    def listar(self):
        if self.contatos.is_empty():
            print("Nenhum contato cadastrado.")
            return

        print("\n--- Lista de Contatos ---")
        for i, contato in enumerate(self.contatos, start=1):
            print(f"{i} - ", end="")
            contato.exibir()

    # Buscar contato
    def buscar(self, nome):
        encontrado = False

        for contato in self.contatos:
            if contato.nome.lower() == nome.lower():
                contato.exibir()
                encontrado = True

        if not encontrado:
            print("Contato não encontrado.")

    # Remover contato
    def remover(self, nome):
        for contato in self.contatos:
            if contato.nome.lower() == nome.lower():
                self.contatos.remove(contato)
                print("Contato removido com sucesso!")
                return

        print("Contato não encontrado.")


# Programa principal
lista = ListaTelefonica()

while True:
    print("\n===== LISTA TELEFÔNICA =====")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Buscar contato")
    print("4 - Remover contato")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome: ")
        telefone = input("Digite o telefone: ")
        lista.adicionar(nome, telefone)

    elif opcao == "2":
        lista.listar()

    elif opcao == "3":
        nome = input("Digite o nome para buscar: ")
        lista.buscar(nome)

    elif opcao == "4":
        nome = input("Digite o nome para remover: ")
        lista.remover(nome)

    elif opcao == "0":
        print("Encerrando programa...")
        break

    else:
        print("Opção inválida. Tente novamente.")