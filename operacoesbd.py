"""
Módulo de operações com o banco de dados MySQL.
Todas as consultas usam parâmetros (%s) para evitar SQL Injection.
"""
import mysql.connector
from mysql.connector import Error


def criarConexao(host, usuario, senha, banco):
    """Abre e retorna uma conexão com o MySQL (ou None se falhar)."""
    try:
        return mysql.connector.connect(host=host, user=usuario,
                                       password=senha, database=banco,
                                       charset="utf8mb4")
    except Error as erro:
        print(f"Erro ao conectar ao banco de dados: {erro}")
        return None


def encerrarConexao(conexao):
    if conexao and conexao.is_connected():
        conexao.close()


def listarBancoDados(conexao, sql, dados=None):
    """Executa um SELECT e retorna a lista de linhas."""
    cursor = conexao.cursor()
    cursor.execute(sql, dados or ())
    resultado = cursor.fetchall()
    cursor.close()
    return resultado


def insertNoBancoDados(conexao, sql, dados):
    """Executa um INSERT e retorna o código (id) gerado."""
    cursor = conexao.cursor()
    cursor.execute(sql, dados)
    conexao.commit()
    novo_id = cursor.lastrowid
    cursor.close()
    return novo_id


def atualizarBancoDados(conexao, sql, dados):
    """Executa UPDATE/DELETE e retorna quantas linhas foram afetadas."""
    cursor = conexao.cursor()
    cursor.execute(sql, dados)
    conexao.commit()
    linhas = cursor.rowcount
    cursor.close()
    return linhas


def excluirBancoDados(conexao, sql, dados):
    return atualizarBancoDados(conexao, sql, dados)
