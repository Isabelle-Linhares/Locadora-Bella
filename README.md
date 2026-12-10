git # 🎬 Locadora Bella

Sistema de gerenciamento de filmes para uma locadora fictícia, feito em Python e executado no terminal. O usuário interage por um menu e pode listar, adicionar, pesquisar, remover e substituir filmes, além de consultar a quantidade total do acervo.

Projeto desenvolvido como atividade prática de lógica de programação.

---

## 📋 Funcionalidades

| Opção | Funcionalidade | O que faz |
|---|---|---|
| 1 | Listar todos os filmes | Mostra todos os filmes cadastrados. Se não houver nenhum, avisa que não existem filmes. |
| 2 | Adicionar filme | Pede o nome do filme e o adiciona ao final da lista. |
| 3 | Pesquisar filme | Pede o código (posição) do filme e mostra o nome correspondente. |
| 4 | Remover filme | Pede o código do filme e o remove da lista. |
| 5 | Quantidade de filmes | Mostra o total de filmes cadastrados. |
| 6 | Substituir filme | Pede o código de um filme e troca o nome por um novo. |
| 7 | Sair | Encerra o programa com uma mensagem de despedida. |

O **código** de um filme é a sua posição na lista, começando em **1**. Por exemplo, na lista inicial:

| Código | Filme |
|---|---|
| 1 | Gente Grande |
| 2 | Viuva Negra |
| 3 | O show de Truman |

---

## 🛠️ Conceitos utilizados

- **Listas** para armazenar os filmes (`append()`, `pop()` e acesso por índice)
- **`while`** para manter o menu em execução até o usuário escolher sair
- **`if` / `elif` / `else`** para tratar cada opção do menu
- **`for`** para percorrer e exibir a lista de filmes
- **`input()`** e **`print()`** para a interação com o usuário
- **`len()`** para contar os filmes e validar os códigos digitados
- **`time.sleep()`** (biblioteca padrão `time`) para a pequena pausa de "carregamento" no início

Não há banco de dados, classes, funções criadas com `def` nem bibliotecas externas.

---

## ▶️ Como executar

**Pré-requisito:** ter o [Python 3](https://www.python.org/downloads/) instalado.

1. Baixe ou copie o arquivo do projeto (por exemplo, `locadora.py`).
2. Abra o terminal na pasta onde o arquivo está salvo.
3. Execute:

```bash
python locadora.py
```

> Em alguns sistemas, o comando pode ser `python3 locadora.py`.

Também é possível executar pelo PyCharm, VS Code ou IDLE, abrindo o arquivo e clicando em *Run*.

---

## 💻 Exemplo de uso

```
Olá, seja bem vindo(a) a Locadora Bella!

Estamos redirecionando você, aguarde...

LOCADORA BELLA!

1- Listar todos os filmes:
2- Adicionar filme:
3- Pesquisar filme:
4- Remover filme:
5- Quantidade de filmes:
6- Substituir filme:
7- Sair

Digite a opção que você deseja: 1

Lista de filmes:

- Gente Grande
- Viuva Negra
- O show de Truman

Digite a opção que você deseja: 2
Digite o nome do filme: Matrix

Filme adicionado com sucesso!

Digite a opção que você deseja: 5
 A quantidade de filmes que temos é: 4
```

---

## ⚙️ Como o código funciona

1. A lista `filmes` começa com três títulos e a variável `opcao` começa em `0`.
2. O programa exibe uma saudação e espera 2 segundos (`time.sleep(2)`).
3. O laço `while opcao != 7` repete o menu até o usuário digitar `7`.
4. A cada volta, o valor digitado é convertido com `int(input(...))` e comparado com `if/elif/else` para executar a funcionalidade escolhida.
5. Nas opções 3, 4 e 6, o código digitado é validado com `codigo >= 1 and codigo <= len(filmes)`. Isso evita erros de posição inexistente e impede que o `0` ou números negativos afetem o último item da lista.
6. Como a lista começa na posição 0 e o usuário enxerga a contagem a partir de 1, o programa usa `codigo - 1` para acessar o filme certo.

---

## ⚠️ Limitações conhecidas

- Se o usuário digitar **letras** em vez de números nas opções que pedem número, o programa encerra com erro (`ValueError`), pois não há tratamento de exceções.
- Os filmes **não são salvos** em arquivo: ao encerrar o programa, as alterações são perdidas e a lista volta ao estado inicial.
- A listagem (opção 1) mostra os filmes sem o código; para pesquisar, remover ou substituir, é preciso contar a posição na lista.

---

## 🚀 Possíveis melhorias

- Numerar os filmes na listagem para facilitar a escolha do código.
- Pesquisar o filme pelo **nome** (ou parte dele), e não só pelo código.
- Tratar entradas inválidas com `try/except`.
- Salvar os filmes em um arquivo para manter os dados entre execuções.

---

## 👩‍💻 Autoria

Projeto desenvolvido por estudante como atividade prática de programação em Python.

