# ==========================================
# PROJETO INTEGRADOR - UNISA
# SISTEMA DE CONTROLE DE ESTOQUE (MULTIPLATAFORMA)
# ==========================================
import os
import sys
from pathlib import Path

# Configura o Terminal para aceitar UTF-8 no Windows e no Mac
if sys.platform.startswith("win"):
    os.system("chcp 65001 > nul 2>&1")

# Garante que o caminho do arquivo funcione perfeitamente no Mac (/) e no Windows (\)
ARQUIVO_ESTOQUE = Path(__file__).resolve().parent / "dados_estoque.txt"

def limpar_tela():
    # 'cls' para Windows, 'clear' para Mac/Linux
    os.system("cls" if os.name == "nt" else "clear")

def carregar_estoque():
    estoque = []
    if ARQUIVO_ESTOQUE.exists():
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
    print("====================================")
    print(" SISTEMA DE GESTÃO DE ESTOQUE - UNISA ")
    print("====================================")
    print("1 - Cadastrar Produto")
    print("2 - Listar Produtos")
    print("3 - Remover Produto")
    print("4 - Sair e Salvar")

def main():
    estoque = carregar_estoque()
    
    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opcao (1-4): ")
        
        if opcao == "1":
            print("\n--- NOVO CADASTRO ---")
            nome = input("Digite o nome do produto: ")
            quantidade = input("Digite a quantidade em estoque: ")
            
            produto = {
                "nome": nome,
                "quantidade": quantidade
            }
            estoque.append(produto)
            print(f"\nSucesso! Produto '{nome}' cadastrado.")
            input("\nPressione ENTER para continuar...")
            limpar_tela()
            
        elif opcao == "2":
            print("\n--- LISTA DE PRODUTOS ---")
            if len(estoque) == 0:
                print("O estoque está vazio.")
            else:
                for i, prod in enumerate(estoque, 1):
                    print(f"{i}. Produto: {prod['nome']} | Quantidade: {prod['quantidade']}")
            input("\nPressione ENTER para continuar...")
            limpar_tela()
                    
        elif opcao == "3":
            print("\n--- REMOVER PRODUTO ---")
            if len(estoque) == 0:
                print("O estoque está vazio. Nada para remover.")
            else:
                for i, prod in enumerate(estoque, 1):
                    print(f"{i}. Produto: {prod['nome']} | Quantidade: {prod['quantidade']}")
                
                try:
                    indice = int(input("\nDigite o numero do item que deseja remover: ")) - 1
                    if 0 <= indice < len(estoque):
                        removido = estoque.pop(indice)
                        print(f"\nProduto '{removido['nome']}' removido com sucesso!")
                    else:
                        print("\nNumero invalido!")
                except ValueError:
                    print("\nPor favor, digite um numero valido.")
            input("\nPressione ENTER para continuar...")
            limpar_tela()
                    
        elif opcao == "4":
            salvar_estoque(estoque)
            print("\nDados salvos com sucesso! Encerrando o sistema... Ate logo!")
            break
        else:
            print("\nOpcao invalida! Tente novamente.")
            input("\nPressione ENTER para continuar...")
            limpar_tela()

if __name__ == "__main__":
    limpar_tela()
    main()
