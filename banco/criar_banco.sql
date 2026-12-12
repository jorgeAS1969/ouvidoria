-- =====================================================
-- Script de criação do banco de dados da Ouvidoria
-- Execute no MySQL Workbench ou no terminal:
--   mysql -u root -p < banco/criar_banco.sql
-- =====================================================

SET NAMES utf8mb4;

CREATE DATABASE IF NOT EXISTS ouvidoria
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_general_ci;

USE ouvidoria;

CREATE TABLE IF NOT EXISTS manifestacoes (
    codigo      INT AUTO_INCREMENT PRIMARY KEY,
    autor       VARCHAR(100) NOT NULL,
    tipo        ENUM('Reclamação', 'Sugestão', 'Elogio') NOT NULL,
    descricao   TEXT NOT NULL,
    data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Dados de exemplo (opcional)
INSERT INTO manifestacoes (autor, tipo, descricao) VALUES
    ('Maria Silva',   'Reclamação', 'A fila da cantina está muito demorada.'),
    ('João Souza',    'Sugestão',   'Instalar mais bebedouros no bloco B.'),
    ('Ana Oliveira',  'Elogio',     'Excelente atendimento na secretaria.');



# ---------- opções do menu ----------
# - Danyllo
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
