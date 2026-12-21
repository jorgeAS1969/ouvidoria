"""
Funcionalidades da Ouvidoria.
Cada função corresponde a uma opção do menu principal.
"""
from operacoesbd import (listarBancoDados, insertNoBancoDados,
                         atualizarBancoDados, excluirBancoDados)

TIPOS = {1: "Reclamação", 2: "Sugestão", 3: "Elogio"}


# ---------- utilitários ----------
def lerInteiro(mensagem):
    """Lê um número inteiro, repetindo até o usuário digitar um válido."""
    while True:
        valor = input(mensagem).strip()
        if valor.isdigit():
            return int(valor)
        print("Valor inválido! Digite um número inteiro.")


def lerTexto(mensagem):
    """Lê um texto não vazio."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo não pode ficar vazio.")


def escolherTipo():
    print("1) Reclamação  2) Sugestão  3) Elogio")
    while True:
        opcao = lerInteiro("Tipo: ")
        if opcao in TIPOS:
            return TIPOS[opcao]
        print("Tipo inválido!")


def exibirManifestacoes(lista):
    if not lista:
        print("Nenhuma manifestação encontrada.")
        return
    for codigo, autor, tipo, descricao in lista:
        print(f"[{codigo}] {tipo} | Autor: {autor}\n    {descricao}")


# ---------- opções do menu ----------
def listarTodas(conexao):
    sql = "SELECT codigo, autor, tipo, descricao FROM manifestacoes ORDER BY codigo"
    exibirManifestacoes(listarBancoDados(conexao, sql))


def listarPorTipo(conexao):
    tipo = escolherTipo()
    sql = ("SELECT codigo, autor, tipo, descricao FROM manifestacoes "
           "WHERE tipo = %s ORDER BY codigo")
    exibirManifestacoes(listarBancoDados(conexao, sql, (tipo,)))


def criarManifestacao(conexao):
    autor = lerTexto("Seu nome: ")
    tipo = escolherTipo()
    descricao = lerTexto("Descrição: ")
    sql = "INSERT INTO manifestacoes (autor, tipo, descricao) VALUES (%s, %s, %s)"
    codigo = insertNoBancoDados(conexao, sql, (autor, tipo, descricao))
    print(f"Manifestação registrada com sucesso! Código: {codigo}")


def exibirQuantidade(conexao):
    sql = "SELECT tipo, COUNT(*) FROM manifestacoes GROUP BY tipo"
    contagem = dict(listarBancoDados(conexao, sql))
    total = sum(contagem.values())
    print(f"Total de manifestações: {total}")
    for tipo in TIPOS.values():
        print(f"  {tipo}: {contagem.get(tipo, 0)}")


def pesquisarPorCodigo(conexao):
    """NOVA FUNCIONALIDADE: pesquisa pelo índice (código)."""
    codigo = lerInteiro("Código da manifestação: ")
    sql = ("SELECT codigo, autor, tipo, descricao FROM manifestacoes "
           "WHERE codigo = %s")
    exibirManifestacoes(listarBancoDados(conexao, sql, (codigo,)))


def pesquisarPorNome(conexao):
    """NOVA FUNCIONALIDADE: pesquisa pelo nome do autor (parcial, sem
    diferenciar maiúsculas/minúsculas)."""
    nome = lerTexto("Nome (ou parte do nome) do autor: ")
    sql = ("SELECT codigo, autor, tipo, descricao FROM manifestacoes "
           "WHERE autor LIKE %s ORDER BY codigo")
    exibirManifestacoes(listarBancoDados(conexao, sql, (f"%{nome}%",)))


def atualizarManifestacao(conexao):
    codigo = lerInteiro("Código da manifestação a atualizar: ")
    descricao = lerTexto("Nova descrição: ")
    sql = "UPDATE manifestacoes SET descricao = %s WHERE codigo = %s"
    if atualizarBancoDados(conexao, sql, (descricao, codigo)):
        print("Manifestação atualizada!")
    else:
        print("Código não encontrado.")


def excluirManifestacao(conexao):
    codigo = lerInteiro("Código da manifestação a excluir: ")
    sql = "DELETE FROM manifestacoes WHERE codigo = %s"
    if excluirBancoDados(conexao, sql, (codigo,)):
        print("Manifestação removida!")
    else:
        print("Código não encontrado.")
