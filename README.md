# Ouvidoria com Banco de Dados (Python + MySQL + Git/GitHub)

Sistema de Ouvidoria em Python, com dados salvos no MySQL, desenvolvido em grupo
com Git e GitHub.

## Funcionalidades

| Opção | Função | Arquivo |
|---|---|---|
| 1 | Listar todas as manifestações | `funcionalidades.py` → `listarTodas` |
| 2 | Listar por tipo (Reclamação/Sugestão/Elogio) | `listarPorTipo` |
| 3 | Criar nova manifestação | `criarManifestacao` |
| 4 | Exibir quantidade (total e por tipo) | `exibirQuantidade` |
| 5 | **Pesquisar por código (índice)** — nova | `pesquisarPorCodigo` |
| 6 | **Pesquisar por nome** — nova | `pesquisarPorNome` |
| 7 | Atualizar manifestação | `atualizarManifestacao` |
| 8 | Excluir manifestação | `excluirManifestacao` |
| 9 | Sair | `main.py` |

## Estrutura do projeto

```
ouvidoria/
├── banco/criar_banco.sql   # cria o banco, a tabela e dados de exemplo
├── config.py               # usuário/senha do MySQL
├── operacoesbd.py          # funções de conexão e SQL
├── funcionalidades.py      # uma função por opção do menu
├── main.py                 # menu principal (rode este)
├── requirements.txt
└── .gitignore
```

---

# PASSO A PASSO

## Parte 1 — Preparar o ambiente (cada integrante faz no seu PC)

1. **Instale o MySQL** (MySQL Community Server + MySQL Workbench). Anote a senha
   do usuário `root` definida na instalação.
2. **Instale o Git**: https://git-scm.com. Depois configure seu nome e e-mail
   (use o MESMO e-mail da sua conta do GitHub, senão os commits não aparecem
   no seu perfil):
   ```bash
   git config --global user.name "Seu Nome"
   git config --global user.email "seuemail@exemplo.com"
   ```
3. **Crie uma conta no GitHub** (se ainda não tiver).
4. **Instale o PyCharm** (Community é suficiente).

## Parte 2 — Criar o repositório (só o LÍDER do grupo faz)

1. No GitHub, clique em **New repository** → nome `ouvidoria` → marque
   *Add a README* → **Create repository**.
2. Vá em **Settings → Collaborators → Add people** e adicione cada colega pelo
   usuário do GitHub. Cada um precisa **aceitar o convite** que chega por e-mail.
3. (Recomendado) **Settings → Branches → Add rule** para a branch `main`,
   marcando *Require a pull request before merging*. Assim ninguém envia código
   direto para a `main` — tudo passa por revisão, o que mostra a colaboração.

## Parte 3 — Clonar o projeto no PyCharm (todos)

1. Copie o link do repositório (botão verde **Code** → HTTPS).
2. No PyCharm: **File → New → Project from Version Control** (ou *Get from VCS*),
   cole o link e clique em **Clone**.
   Pelo terminal seria: `git clone https://github.com/USUARIO/ouvidoria.git`
3. Instale a biblioteca do MySQL no terminal do PyCharm:
   ```bash
   pip install -r requirements.txt
   ```

## Parte 4 — Criar o banco de dados (todos)

1. Abra o **MySQL Workbench** e conecte no servidor local.
2. **File → Open SQL Script** → abra `banco/criar_banco.sql` → clique no raio ⚡
   para executar.
3. Confira: `SELECT * FROM ouvidoria.manifestacoes;` deve mostrar 3 linhas.
4. No arquivo `config.py`, coloque sua senha. **Melhor ainda**: não altere o
   arquivo e defina a senha numa variável de ambiente, para não publicá-la no
   GitHub. No PyCharm: *Run → Edit Configurations → Environment variables* →
   `OUVIDORIA_SENHA=suasenha`.

## Parte 5 — Dividir as tarefas

Crie no GitHub uma **Issue** para cada tarefa (aba *Issues → New issue*) e
atribua a um integrante (*Assignees*). Sugestão para 5 pessoas:

| Integrante | Tarefa | Branch |
|---|---|---|
| Aluno 1 (líder) | Estrutura inicial, `criar_banco.sql`, `config.py`, `.gitignore` | `feature/estrutura` |
| Aluno 2 | `operacoesbd.py` (conexão e funções SQL) | `feature/operacoes-bd` |
| Aluno 3 | Listar, listar por tipo, quantidade | `feature/listagens` |
| Aluno 4 | Criar, atualizar e excluir | `feature/crud` |
| Aluno 5 | **Pesquisa por código e por nome** + `main.py` (menu) | `feature/pesquisas` |

> A ordem importa: o Aluno 1 sobe a estrutura primeiro; depois o Aluno 2;
> depois os demais trabalham em paralelo.

## Parte 6 — O ciclo de trabalho de CADA integrante

Repita para cada tarefa:

```bash
# 1. Atualize sua main com o que os colegas já enviaram
git checkout main
git pull

# 2. Crie a sua branch
git checkout -b feature/pesquisas

# 3. Escreva o código, teste rodando main.py ...

# 4. Salve no Git (faça vários commits pequenos e com mensagem clara)
git add funcionalidades.py
git commit -m "Adiciona pesquisa de manifestação por nome"

# 5. Envie a branch para o GitHub
git push -u origin feature/pesquisas
```

No PyCharm o mesmo pode ser feito pelos menus: canto inferior direito
(nome da branch) → **New Branch**; **Git → Commit** (Ctrl+K);
**Git → Push** (Ctrl+Shift+K); **Git → Pull**.

## Parte 7 — Pull Request e revisão

1. Depois do `push`, o GitHub mostra o botão **Compare & pull request**.
2. Escreva o que foi feito e, na descrição, `Closes #5` (número da Issue)
   para fechá-la automaticamente.
3. Em **Reviewers**, escolha um colega.
4. O colega abre a aba **Files changed**, comenta se precisar e clica em
   **Review changes → Approve**.
5. Clique em **Merge pull request**. Pronto: o código entrou na `main`.
6. Todos rodam `git pull` na `main` para receber a novidade.

## Parte 8 — Resolvendo conflitos

Se duas pessoas alteraram as mesmas linhas, o Git avisa *CONFLICT*. Para resolver:

```bash
git checkout feature/minha-branch
git pull origin main          # traz a main para sua branch
```

O PyCharm abre a janela **Merge Revisions**: escolha o que fica (lado esquerdo,
direito ou os dois), clique em **Apply**, depois:

```bash
git add .
git commit -m "Resolve conflito com a main"
git push
```

Dica para evitar conflitos: cada pessoa mexe principalmente nas suas funções.
Por isso cada opção do menu é uma função separada em `funcionalidades.py`.

## Parte 9 — Executar e testar

```bash
python main.py
```

Teste sugerido: opção 5 com código `2` → mostra a sugestão do João;
opção 6 com `mar` → encontra "Maria Silva" (a busca aceita parte do nome e
ignora maiúsculas/minúsculas).

## Parte 10 — Entrega (o que o professor vai olhar)

- Aba **Insights → Contributors**: commits de todos os integrantes.
- Aba **Pull requests → Closed**: PRs revisados e mesclados.
- Aba **Issues**: tarefas divididas.
- Código usando MySQL (`operacoesbd.py` + `criar_banco.sql`).

---

## Como as novas pesquisas funcionam

**Por código (índice):** a coluna `codigo` é a chave primária da tabela; a
busca usa `WHERE codigo = %s` e retorna no máximo uma manifestação.

**Por nome:** usa `WHERE autor LIKE %s` com `%nome%`, achando qualquer autor
cujo nome contenha o texto digitado.

Em ambas, o valor é passado como parâmetro (`%s`) e não concatenado na string
SQL. Isso protege contra **SQL Injection**.
