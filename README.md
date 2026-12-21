# Ouvidoria com Banco de Dados (Python + MySQL)

Projeto individual de **Jorge Alves**.

Sistema de Ouvidoria em Python que guarda as manifestações (reclamações,
sugestões e elogios) num banco de dados MySQL. O desenvolvimento foi feito
com Git e GitHub, com uma branch e um Pull Request para cada funcionalidade.

## Funcionalidades

1. Listar todas as manifestações
2. Listar manifestações por tipo
3. Criar nova manifestação
4. Exibir quantidade de manifestações
5. **Pesquisar manifestação por código (índice)** (nova)
6. **Pesquisar manifestação por nome** (nova)
7. Atualizar manifestação
8. Excluir manifestação
9. Sair

## Arquivos

| Arquivo | Função |
|---|---|
| `banco/criar_banco.sql` | Cria o banco `ouvidoria`, a tabela e dados de exemplo |
| `config.py` | Dados de acesso ao MySQL |
| `operacoesbd.py` | Conexão e comandos SQL |
| `funcionalidades.py` | Uma função para cada opção do menu |
| `main.py` | Menu principal |

## Como executar

1. Crie o banco no MySQL:
   ```bash
   mysql -u root -p < banco/criar_banco.sql
   ```
2. Instale a biblioteca:
   ```bash
   pip3 install -r requirements.txt
   ```
3. Coloque a sua senha do MySQL no `config.py`.
4. Rode:
   ```bash
   python3 main.py
   ```

## Como as pesquisas funcionam

- **Por código:** `WHERE codigo = %s`, usando a chave primária da tabela.
- **Por nome:** `WHERE autor LIKE %s` com `%nome%`, que encontra parte do nome
  sem diferenciar maiúsculas de minúsculas.

Os valores são passados como parâmetros (`%s`), o que protege contra
SQL Injection.
