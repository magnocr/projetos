# 🚀 Automated ETL Pipeline with Python, Selenium and SQLite

[English](#english) | [Português](#portugues)

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.34.2-green)
![Pandas](https://img.shields.io/badge/Pandas-2.3.1-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)

<a id="english"></a>
## 🇺🇸 English

### Project overview

This project is an evolution of the previous web automation and data extraction project using Python and Selenium. While the previous implementation extracted product names and exported them to CSV files, this version introduces automated pagination, data transformation using regular expressions and Pandas, and persistent storage in a relational SQLite database.

The objective is to demonstrate a practical ETL (Extract, Transform, Load) pipeline by collecting laptop product titles from Amazon and extracting technical specifications from unstructured text.

### Main features

- Automated Chrome navigation using Selenium WebDriver.
- Product search using the query `15 inch laptop`.
- HTML element location using XPath and explicit waits of up to 10 seconds.
- Automated navigation across search result pages.
- Collection of up to 100 records, with early termination if the next-page button cannot be found or the browser window is unavailable during pagination.
- Extraction of RAM, storage and processor information using regular expressions.
- Handling unmatched specifications with the literal value `N/A`.
- Structured data processing with Pandas DataFrames.
- Loading data into an SQLite database.
- Browser cleanup using `try/finally` around the extraction loop.

### ETL architecture

```mermaid
flowchart TD
    A[Amazon search results] --> B[Selenium and XPath extraction]
    B --> C[Filter product titles]
    C --> D[Extract specifications with Regex]
    D --> E[Build Pandas DataFrame]
    E --> F{100 records or no next page?}
    F -->|No| G[Navigate to next page]
    G --> B
    F -->|Yes| H[Close browser]
    H --> I[Load into SQLite]
    I --> J[laptops table]
```

| Stage | Implementation |
|---|---|
| Extract | Selenium, XPath, explicit waits and pagination |
| Transform | Text filtering, Regex, missing-value representation and Pandas |
| Load | `sqlite3` and `DataFrame.to_sql()` |

### Project structure

```text
project/
├── projeto4_v1.py    # ETL pipeline
├── laptops.db        # Generated SQLite database
├── requirements.txt  # Python dependencies
├── LEIAME.txt        # Original course instructions (optional)
└── README.md         # Bilingual documentation
```

### Code walkthrough

1. **Initialization:** launches Chrome, opens the Amazon search page and initializes an empty DataFrame.
2. **Extraction:** waits for product title elements to be present and reads their `textContent` using Selenium.
3. **Filtering:** selects titles containing `15` or `15.6`, up to the 100-record limit.
4. **Transformation:** uses `re.search()` to identify memory, storage and processor patterns. Unmatched values are recorded as `N/A`. Each record is appended to the main DataFrame using `pd.concat()`.
5. **Pagination:** locates the next-page link, clicks it using JavaScript and waits two seconds before continuing.
6. **Loading:** opens or creates `laptops.db` and writes the DataFrame to the `laptops` table using `to_sql()` with `if_exists='replace'` and `index=False`.
7. **Completion:** closes the database connection and prints the number of stored records. The browser is closed in a `finally` block before loading.

### Technologies

| Technology | Purpose |
|---|---|
| Python 3.13 | Pipeline implementation |
| Selenium 4.34.2 | Browser automation |
| Pandas 2.3.1 | Data transformation |
| SQLite / sqlite3 | Relational data storage |
| Regex / re | Technical specification extraction |
| XPath | HTML element location |
| time | Fixed pagination delay |
| Conda | Environment management |

### Database schema

Database: `laptops.db` — Table: `laptops`

| Column | SQLite type | Description |
|---|---|---|
| Name | TEXT | Full product title |
| Memory | TEXT | RAM specification matched in the title |
| Storage | TEXT | SSD or HDD specification matched in the title |
| Processor | TEXT | Processor pattern matched in the title |

### Results

The supplied SQLite database was inspected directly, without running a new scraping session.

| Metric | Result |
|---|---:|
| Stored records | 100 |
| Distinct product titles | 97 |
| Memory values marked N/A | 44 |
| Storage values marked N/A | 31 |
| Processor values marked N/A | 40 |

The results demonstrate the transition from unstructured product titles to a structured relational table. `N/A` indicates that the corresponding regular expression did not match; it does not necessarily mean that the product lacks that specification.

### Installation and execution

Prerequisites: Conda, Google Chrome and internet access. Run the commands from the project directory. Rename the supplied `requirements(7).txt` to `requirements.txt` if necessary.

```bash
conda create --name dsaprocp4 python=3.13
conda activate dsaprocp4
conda install pip
pip install -r requirements.txt
python projeto4_v1.py
```

The script creates or updates `laptops.db` in the current working directory. Each successful run replaces the existing `laptops` table; back up the database if historical data is needed.

Example SQL queries (using an SQLite client):

```sql
SELECT * FROM laptops LIMIT 10;
SELECT COUNT(*) AS total_records FROM laptops;
SELECT Memory, COUNT(*) AS total
FROM laptops
GROUP BY Memory
ORDER BY total DESC;
```

### Limitations and future improvements

- The title filter is a substring check, not a validated screen-size measurement.
- Regex patterns may miss specifications written in different formats or return partial processor names.
- Duplicate titles are not removed; there is no primary key or product identifier.
- The table is replaced on each successful run rather than preserving historical data.
- Fixed delays and XPath selectors may be affected by page changes, loading issues or access restrictions. Unhandled extraction errors may prevent the database load.
- Future improvements: stronger validation, deduplication, page-change waits, structured logging, modular ETL functions, automated tests and incremental loading.

This is an educational project. Respect website terms, access restrictions and applicable data collection rules.

### Acknowledgments

Project developed as part of studies at Data Science Academy (DSA), focused on Python, web automation and data pipelines.

---

<a id="portugues"></a>
## 🇧🇷 Português

### Sobre o projeto

Este projeto é uma evolução do projeto anterior de automação web e extração de dados utilizando Python e Selenium. Enquanto a implementação anterior extraía nomes de produtos e exportava os resultados em arquivos CSV, esta versão introduz paginação automática, transformação de dados com expressões regulares e Pandas, além do armazenamento persistente em um banco de dados relacional SQLite.

O objetivo é demonstrar um pipeline ETL (Extração, Transformação e Carga) na prática, coletando títulos de notebooks na Amazon e extraindo especificações técnicas de textos não estruturados.

### Principais funcionalidades

- Automação da navegação no Chrome com Selenium WebDriver.
- Pesquisa de produtos utilizando a consulta `15 inch laptop`.
- Localização de elementos HTML com XPath e esperas explícitas de até 10 segundos.
- Navegação automática entre páginas de resultados.
- Coleta de até 100 registros, com encerramento antecipado caso o botão de próxima página não seja encontrado ou a janela esteja indisponível durante a paginação.
- Extração de memória RAM, armazenamento e processador com expressões regulares.
- Tratamento de especificações não identificadas com o valor literal `N/A`.
- Estruturação de dados com DataFrames do Pandas.
- Carga dos dados em um banco SQLite.
- Encerramento do navegador com `try/finally` envolvendo o laço de extração.

### Arquitetura ETL

```mermaid
flowchart TD
    A[Resultados da Amazon] --> B[Extração com Selenium e XPath]
    B --> C[Filtragem dos títulos]
    C --> D[Extração de especificações com Regex]
    D --> E[Construção do DataFrame Pandas]
    E --> F{100 registros ou sem próxima página?}
    F -->|Não| G[Navegar para próxima página]
    G --> B
    F -->|Sim| H[Fechar navegador]
    H --> I[Carga no SQLite]
    I --> J[Tabela laptops]
```

| Etapa | Implementação |
|---|---|
| Extração | Selenium, XPath, esperas explícitas e paginação |
| Transformação | Filtragem textual, Regex, representação de dados ausentes e Pandas |
| Carga | `sqlite3` e `DataFrame.to_sql()` |

### Estrutura do projeto

```text
projeto/
├── projeto4_v1.py    # Pipeline ETL
├── laptops.db        # Banco SQLite gerado
├── requirements.txt  # Dependências Python
├── LEIAME.txt        # Instruções originais do curso (opcional)
└── README.md         # Documentação bilíngue
```

### Descrição do código

1. **Inicialização:** abre o Chrome, acessa a página de pesquisa da Amazon e inicializa um DataFrame vazio.
2. **Extração:** aguarda a presença dos elementos dos títulos e lê o atributo `textContent` utilizando Selenium.
3. **Filtragem:** seleciona títulos contendo `15` ou `15.6`, respeitando o limite de 100 registros.
4. **Transformação:** utiliza `re.search()` para identificar padrões de memória, armazenamento e processador. Valores não identificados recebem `N/A`. Cada registro é concatenado ao DataFrame principal com `pd.concat()`.
5. **Paginação:** localiza o link da próxima página, realiza o clique via JavaScript e aguarda dois segundos antes de continuar.
6. **Carga:** abre ou cria o banco `laptops.db` e grava o DataFrame na tabela `laptops` com `to_sql()`, utilizando `if_exists='replace'` e `index=False`.
7. **Finalização:** encerra a conexão com o banco e exibe a quantidade de registros armazenados. O navegador é fechado no bloco `finally` antes da carga.

### Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.13 | Implementação do pipeline |
| Selenium 4.34.2 | Automação do navegador |
| Pandas 2.3.1 | Transformação de dados |
| SQLite / sqlite3 | Armazenamento relacional |
| Regex / re | Extração de especificações técnicas |
| XPath | Localização de elementos HTML |
| time | Espera fixa na paginação |
| Conda | Gerenciamento de ambiente |

### Estrutura do banco de dados

Banco: `laptops.db` — Tabela: `laptops`

| Coluna | Tipo SQLite | Descrição |
|---|---|---|
| Name | TEXT | Título completo do produto |
| Memory | TEXT | Especificação de RAM identificada no título |
| Storage | TEXT | Especificação de SSD ou HDD identificada no título |
| Processor | TEXT | Padrão de processador identificado no título |

### Resultados obtidos

O banco SQLite disponibilizado foi consultado diretamente, sem executar uma nova coleta.

| Indicador | Resultado |
|---|---:|
| Registros armazenados | 100 |
| Títulos distintos | 97 |
| Valores N/A em memória | 44 |
| Valores N/A em armazenamento | 31 |
| Valores N/A em processador | 40 |

Os resultados demonstram a transformação de títulos não estruturados em uma tabela relacional. `N/A` indica que a expressão regular não encontrou um padrão correspondente, e não necessariamente que o produto não possui a especificação.

### Instalação e execução

Pré-requisitos: Conda, Google Chrome e acesso à internet. Execute os comandos no diretório do projeto. Renomeie o arquivo `requirements(7).txt` para `requirements.txt`, caso necessário.

```bash
conda create --name dsaprocp4 python=3.13
conda activate dsaprocp4
conda install pip
pip install -r requirements.txt
python projeto4_v1.py
```

O script cria ou atualiza `laptops.db` no diretório de trabalho atual. Cada execução bem-sucedida substitui a tabela `laptops`; faça backup do banco caso precise preservar o histórico.

Exemplos de consultas SQL (utilizando um cliente SQLite):

```sql
SELECT * FROM laptops LIMIT 10;
SELECT COUNT(*) AS total_registros FROM laptops;
SELECT Memory, COUNT(*) AS total
FROM laptops
GROUP BY Memory
ORDER BY total DESC;
```

### Limitações e melhorias futuras

- O filtro de títulos verifica a presença de números no texto, sem validar efetivamente o tamanho da tela.
- As expressões regulares podem não identificar especificações em formatos diferentes ou retornar nomes parciais de processadores.
- Não há remoção de títulos duplicados, chave primária ou identificador de produto.
- A tabela é substituída a cada execução bem-sucedida, sem preservar histórico.
- Esperas fixas e seletores XPath podem ser afetados por mudanças na página, problemas de carregamento ou restrições de acesso. Erros não tratados na extração podem impedir a carga.
- Melhorias futuras: validação mais robusta, deduplicação, esperas por mudança de página, logging estruturado, funções ETL modulares, testes automatizados e carga incremental.

Este projeto possui finalidade educacional. Respeite os termos de uso dos sites, as restrições de acesso e as regras aplicáveis à coleta de dados.

### Créditos

Projeto desenvolvido durante os estudos na Data Science Academy (DSA), com foco em Python, automação web e pipelines de dados.
