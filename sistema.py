# ==========================================
# PROJETO INTEGRADOR - UNISA
# Sistema de Controle de Estoque
# ==========================================

import os
import sys
from datetime import datetime
from pathlib import Path

if sys.platform.startswith("win"):
    os.system("chcp 65001 > nul 2>&1")

PASTA_PROGRAMA = Path(__file__).resolve().parent
ARQUIVO_ESTOQUE = PASTA_PROGRAMA / "dados_estoque.txt"
ARQUIVO_RELATORIO = PASTA_PROGRAMA / "relatorio_estoque.txt"


def limpar_tela():
    """Limpa o terminal, respeitando o sistema operacional."""
    os.system("cls" if os.name == "nt" else "clear")


def carregar_estoque():
    """Carrega os produtos do arquivo, ignorando linhas inválidas."""
    estoque = []
    if not ARQUIVO_ESTOQUE.exists():
        return estoque

    try:
        with ARQUIVO_ESTOQUE.open("r", encoding="utf-8") as arquivo:
            for numero_linha, linha in enumerate(arquivo, start=1):
                partes = linha.rstrip("\r\n").split(";")
                if len(partes) != 2:
                    print(f"Aviso: linha {numero_linha} ignorada (formato inválido).")
                    continue

                nome = partes[0].strip()
                try:
                    quantidade = int(partes[1].strip())
                except ValueError:
                    print(f"Aviso: linha {numero_linha} ignorada (quantidade inválida).")
                    continue

                if not nome or quantidade <= 0:
                    print(f"Aviso: linha {numero_linha} ignorada (dados inválidos).")
                    continue

                estoque.append({"nome": nome, "quantidade": quantidade})
    except OSError as erro:
        print(f"Não foi possível ler o arquivo de estoque: {erro}")

    return estoque


def salvar_estoque(estoque):
    """Salva o estoque em UTF-8. Retorna True se a gravação for concluída."""
    try:
        with ARQUIVO_ESTOQUE.open("w", encoding="utf-8", newline="\n") as arquivo:
            for produto in estoque:
                arquivo.write(f"{produto['nome']};{produto['quantidade']}\n")
        return True
    except OSError as erro:
        print(f"Erro ao salvar o estoque: {erro}")
        return False


def gerar_relatorio(estoque):
    """Gera um relatório textual com os produtos e os totais do estoque."""
    total_produtos = len(estoque)
    total_unidades = sum(produto["quantidade"] for produto in estoque)
    data_hora = datetime.now().strftime("%d/%m/%Y às %H:%M:%S")

    linhas = [
        "RELATÓRIO DE ESTOQUE - UNISA",
        "=" * 40,
        f"Data de geração: {data_hora}",
        f"Quantidade de produtos cadastrados: {total_produtos}",
        f"Total de unidades em estoque: {total_unidades}",
        "",
        "PRODUTOS",
        "-" * 40,
    ]

    if estoque:
        for indice, produto in enumerate(estoque, start=1):
            linhas.append(
                f"{indice}. {produto['nome']} - {produto['quantidade']} unidade(s)"
            )
    else:
        linhas.append("Estoque vazio.")

    try:
        ARQUIVO_RELATORIO.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        return True
    except OSError as erro:
        print(f"Erro ao gerar o relatório: {erro}")
        return False


def exibir_menu():
    print("====================================")
    print(" SISTEMA DE GESTÃO DE ESTOQUE - UNISA")
    print("====================================")
    print("1 - Cadastrar Produto")
    print("2 - Listar Produtos")
    print("3 - Buscar Produto")
    print("4 - Ordenar Estoque (Ordem Alfabética)")
    print("5 - Remover Produto")
    print("6 - Gerar Relatório e Salvar (Sair)")


def pausar_e_limpar():
    input("\nPressione ENTER para continuar...")
    limpar_tela()


def cadastrar_produto(estoque):
    print("\n--- CADASTRO DE PRODUTO ---")
    nome = input("Digite o nome do produto: ").strip()

    if not nome:
        print("O nome do produto não pode ficar vazio.")
        return
    if ";" in nome or "\n" in nome or "\r" in nome:
        print("O nome não pode conter ponto e vírgula ou quebra de linha.")
        return
    if any(produto["nome"].casefold() == nome.casefold() for produto in estoque):
        print("Já existe um produto cadastrado com esse nome.")
        return

    entrada_quantidade = input("Digite a quantidade em estoque: ").strip()
    try:
        quantidade = int(entrada_quantidade)
        if quantidade <= 0:
            print("A quantidade deve ser um número inteiro maior que zero.")
            return
    except ValueError:
        print("Quantidade inválida. Digite um número inteiro positivo.")
        return

    produto = {"nome": nome, "quantidade": quantidade}
    estoque.append(produto)
    if salvar_estoque(estoque):
        print(f"Produto '{nome}' cadastrado e salvo com sucesso!")
    else:
        estoque.pop()
        print("O cadastro não foi mantido porque não foi possível salvar os dados.")


def listar_produtos(estoque):
    print("\n--- LISTA DE PRODUTOS ---")
    if not estoque:
        print("O estoque está vazio.")
        return
    for indice, produto in enumerate(estoque, start=1):
        print(f"{indice}. Produto: {produto['nome']} | Quantidade: {produto['quantidade']}")


def buscar_produto(estoque):
    print("\n--- BUSCAR PRODUTO ---")
    if not estoque:
        print("O estoque está vazio.")
        return

    termo = input("Digite o nome (ou parte do nome) do produto: ").strip().casefold()
    if not termo:
        print("Digite um termo para realizar a busca.")
        return

    encontrados = [produto for produto in estoque if termo in produto["nome"].casefold()]
    if encontrados:
        print(f"\nProdutos encontrados ({len(encontrados)}):")
        for produto in encontrados:
            print(f"- Produto: {produto['nome']} | Quantidade: {produto['quantidade']}")
    else:
        print("Nenhum produto encontrado com esse termo.")


def ordenar_estoque(estoque):
    print("\n--- ORDENAR ESTOQUE ---")
    if not estoque:
        print("O estoque está vazio.")
        return
    estoque.sort(key=lambda produto: produto["nome"].casefold())
    if salvar_estoque(estoque):
        print("Estoque ordenado alfabeticamente e salvo com sucesso!")
    else:
        print("O estoque foi ordenado na memória, mas não foi possível salvar a alteração.")
    listar_produtos(estoque)


def remover_produto(estoque):
    print("\n--- REMOVER PRODUTO ---")
    if not estoque:
        print("O estoque está vazio. Nada para remover.")
        return

    listar_produtos(estoque)
    try:
        indice = int(input("\nDigite o número do item que deseja remover: ")) - 1
    except ValueError:
        print("Por favor, digite um número inteiro válido.")
        return

    if not 0 <= indice < len(estoque):
        print("Número inválido. Nenhum produto foi removido.")
        return

    produto = estoque[indice]
    confirmacao = input(f"Confirma a remoção de '{produto['nome']}'? (s/n): ").strip().casefold()
    if confirmacao != "s":
        print("Remoção cancelada.")
        return

    removido = estoque.pop(indice)
    if salvar_estoque(estoque):
        print(f"Produto '{removido['nome']}' removido e alteração salva com sucesso!")
    else:
        estoque.insert(indice, removido)
        print("Não foi possível salvar. O produto foi mantido no estoque.")


def main():
    estoque = carregar_estoque()

    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção (1-6): ").strip()

        if opcao == "1":
            cadastrar_produto(estoque)
            pausar_e_limpar()
        elif opcao == "2":
            listar_produtos(estoque)
            pausar_e_limpar()
        elif opcao == "3":
            buscar_produto(estoque)
            pausar_e_limpar()
        elif opcao == "4":
            ordenar_estoque(estoque)
            pausar_e_limpar()
        elif opcao == "5":
            remover_produto(estoque)
            pausar_e_limpar()
        elif opcao == "6":
            if salvar_estoque(estoque) and gerar_relatorio(estoque):
                print(f"\nRelatório gerado em: {ARQUIVO_RELATORIO.name}")
                print(f"Dados salvos em: {ARQUIVO_ESTOQUE.name}")
                print("Encerrando o sistema... Até logo!")
                break
            print("Não foi possível concluir o salvamento e a geração do relatório.")
            pausar_e_limpar()
        else:
            print("Opção inválida! Escolha uma opção de 1 a 6.")
            pausar_e_limpar()


if __name__ == "__main__":
    limpar_tela()
    main()
