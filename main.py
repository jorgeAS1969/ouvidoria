"""
Sistema de Ouvidoria - menu principal.
Execute com:  python main.py
"""
import config
from operacoesbd import criarConexao, encerrarConexao
from funcionalidades import (lerInteiro, listarTodas, listarPorTipo,
                             criarManifestacao, exibirQuantidade,
                             pesquisarPorCodigo, pesquisarPorNome,
                             atualizarManifestacao, excluirManifestacao)

MENU = """
========== OUVIDORIA ==========
1) Listar todas as manifestações
2) Listar manifestações por tipo
3) Criar nova manifestação
4) Exibir quantidade de manifestações
5) Pesquisar manifestação por código
6) Pesquisar manifestação por nome
7) Atualizar manifestação
8) Excluir manifestação
9) Sair
==============================="""

OPCOES = {
    1: listarTodas,
    2: listarPorTipo,
    3: criarManifestacao,
    4: exibirQuantidade,
    5: pesquisarPorCodigo,
    6: pesquisarPorNome,
    7: atualizarManifestacao,
    8: excluirManifestacao,
}


def main():
    conexao = criarConexao(config.HOST, config.USUARIO, config.SENHA, config.BANCO)
    if conexao is None:
        print("Não foi possível iniciar a Ouvidoria. Verifique o config.py.")
        return

    opcao = 0
    while opcao != 9:
        print(MENU)
        opcao = lerInteiro("Escolha uma opção: ")
        if opcao in OPCOES:
            OPCOES[opcao](conexao)
        elif opcao != 9:
            print("Opção inválida!")

    encerrarConexao(conexao)
    print("Obrigado por usar a Ouvidoria!")


if __name__ == "__main__":
    main()
