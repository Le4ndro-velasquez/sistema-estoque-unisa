# ==========================================
# PROJETO INTEGRADOR - UNISA
# SISTEMA DE CONTROLE DE ESTOQUE
# ==========================================
import os

ARQUIVO_ESTOQUE = "dados_estoque.txt"

def carregar_estoque():
    estoque = []
    if os.path.exists(ARQUIVO_ESTOQUE):
        with open(ARQUIVO_ESTOQUE, "r", encoding="utf-8") as f:
            for linha in f:
                partes = linha.strip().split(";")
                if len(partes) == 2:
                    estoque.append({"nome": partes[0], "quantidade": partes[1]})
    return estoque

def salvar_estoque(estoque):
    with open(ARQUIVO_ESTOQUE, "w", encoding="utf-8") as f:
        for prod in estoque:
            f.write(f"{prod['nome']};{prod['quantidade']}\n")

def exibir_menu():
    print("\n=== SISTEMA DE GESTÃO DE ESTOQUE ===")
    print("1 - Cadastrar Produto")
    print("2 - Listar Produtos")
    print("3 - Remover Produto")
    print("4 - Sair e Salvar")

def main():
    estoque = carregar_estoque()
    
    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção (1-4): ")
        
        if opcao == "1":
            print("\n--- NOVO CADASTRO ---")
            nome = input("Digite o nome do produto: ")
            quantidade = input("Digite a quantidade em estoque: ")
            
            produto = {
                "nome": nome,
                "quantidade": quantidade
            }
            estoque.append(produto)
            print(f"Sucesso! Produto '{nome}' cadastrado.")
            
        elif opcao == "2":
            print("\n--- LISTA DE PRODUTOS ---")
            if len(estoque) == 0:
                print("O estoque está vazio.")
            else:
                for i, prod in enumerate(estoque, 1):
                    print(f"{i}. Produto: {prod['nome']} | Quantidade: {prod['quantidade']}")
                    
        elif opcao == "3":
            print("\n--- REMOVER PRODUTO ---")
            if len(estoque) == 0:
                print("O estoque está vazio. Nada para remover.")
            else:
                for i, prod in enumerate(estoque, 1):
                    print(f"{i}. Produto: {prod['nome']} | Quantidade: {prod['quantidade']}")
                
                try:
                    indice = int(input("Digite o número do item que deseja remover: ")) - 1
                    if 0 <= indice < len(estoque):
                        removido = estoque.pop(indice)
                        print(f"Produto '{removido['nome']}' removido com sucesso!")
                    else:
                        print("Número inválido!")
                except ValueError:
                    print("Por favor, digite um número válido.")
                    
        elif opcao == "4":
            salvar_estoque(estoque)
            print("\Dados salvos com sucesso! Encerrando o sistema... Até logo!")
            break
        else:
            print("\nOpção inválida! Tente novamente.")

if __name__ == "__main__":
    main()
