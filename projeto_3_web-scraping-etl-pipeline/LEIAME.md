
# 🚗 Pipeline ETL Automatizado com Web Scraping e Python

## 📌 Visão Geral

Este projeto consiste no desenvolvimento de um pipeline automatizado de Engenharia de Dados utilizando Python para extração, transformação e carga de informações (ETL).

A solução realiza a coleta automatizada de dados de veículos disponibilizados em uma página HTML, aplica tratamentos e padronizações e disponibiliza as informações em uma planilha Excel e em um banco de dados relacional SQLite.

O projeto demonstra como transformar informações não estruturadas de páginas web em bases de dados estruturadas e disponíveis para análises.

## 🎯 Objetivos do Projeto

- Automatizar a extração de dados por meio de Web Scraping.
- Desenvolver um pipeline de ETL utilizando Python.
- Realizar limpeza, tratamento e padronização de dados.
- Tratar valores ausentes e converter tipos de dados.
- Automatizar a geração de planilhas Excel.
- Armazenar informações em um banco de dados relacional.
- Reduzir atividades manuais de coleta e processamento de informações.

## 🛠️ Tecnologias e Bibliotecas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento e automação do pipeline |
| Requests | Requisições HTTP e extração do conteúdo web |
| BeautifulSoup | Parsing HTML e identificação dos dados |
| OpenPyXL | Geração automatizada de arquivos Excel |
| SQLite3 | Armazenamento em banco de dados relacional |
| SQL | Criação de tabelas e inserção de registros |
| Pathlib | Gerenciamento dinâmico de diretórios e arquivos |
| HTML | Fonte de dados para extração |
| OS | Interação com o sistema operacional |
| Time | Controle de intervalos durante a execução |
| Git e GitHub | Versionamento e documentação |

## ⚙️ Arquitetura da Solução

```mermaid
flowchart TD
    A["Fonte de Dados HTML"] --> B["Servidor Web Local"]
    B --> C["Extract - Requests e BeautifulSoup"]
    C --> D["Transform - Limpeza e Padronização"]
    D --> E["Load - Excel"]
    D --> F["Load - SQLite"]
    E --> G["Dados Disponíveis para Análise"]
    F --> G
```

## 🔄 Etapas do Pipeline

### 1. Extração de Dados (Extract)

A extração é realizada por meio de requisições HTTP utilizando a biblioteca Requests.

Com o BeautifulSoup, o conteúdo HTML é interpretado e os elementos que contêm as informações dos veículos são identificados.

Os dados coletados incluem:

- Nome do veículo.
- Potência do motor.
- Peso do veículo.
- Tempo de aceleração.

### 2. Transformação de Dados (Transform)

Após a extração, os dados passam por um processo de tratamento e padronização.

Principais operações:

- Tratamento de valores ausentes.
- Remoção de caracteres desnecessários.
- Conversão de tipos de dados.
- Conversão de peso de libras para quilogramas.
- Organização dos registros em estruturas de dados Python.

### 3. Carga de Dados (Load)

Os dados processados são disponibilizados em dois formatos:

**Microsoft Excel**

Geração automatizada de uma planilha estruturada utilizando a biblioteca OpenPyXL, permitindo a exploração das informações por usuários de negócio.

**Banco de Dados SQLite**

Criação automatizada de uma tabela relacional e inserção dos registros utilizando comandos SQL, permitindo consultas e análises posteriores.

## 📂 Arquivos Gerados

Os arquivos resultantes são armazenados automaticamente no diretório `Arquivos_execucao`.

| Arquivo | Descrição |
|---|---|
| dsa_dados.xlsx | Planilha Excel com os dados processados |
| dsa_database.db | Banco de dados SQLite com os registros extraídos |

O gerenciamento dos caminhos é realizado utilizando Pathlib, reduzindo a dependência de caminhos absolutos para os arquivos de saída.

## 📈 Aplicações e Valor para o Negócio

A arquitetura desenvolvida pode ser adaptada para diferentes cenários corporativos, como:

- Monitoramento de preços de produtos.
- Inteligência de mercado.
- Análise de concorrentes.
- Coleta automatizada de informações públicas.
- Enriquecimento de bases de dados.
- Alimentação de dashboards e indicadores.
- Integração de informações provenientes de diferentes fontes.
- Redução de atividades operacionais repetitivas.

A automação desses processos contribui para ganhos de produtividade, padronização das informações e maior disponibilidade de dados para a tomada de decisão.

## 🧠 Competências Desenvolvidas

- Engenharia de Dados.
- Data Analytics.
- Web Scraping.
- Desenvolvimento de Pipelines ETL.
- Automação de Processos.
- Data Extraction.
- Data Transformation.
- Data Integration.
- Data Quality.
- Bancos de Dados Relacionais.
- Programação Modular.
- Manipulação de Arquivos.
- SQL.
- Python.

## 🚀 Como Executar o Projeto

### 1. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 2. Inicializar o servidor web local

No terminal, dentro do diretório que contém a página HTML:

```bash
python -m http.server 8888
```

### 3. Configurar a URL

Verifique se a variável `url` do script corresponde ao endereço da página HTML disponibilizada pelo servidor local.

Caso a página inicial esteja na raiz do servidor:

```python
url = "http://localhost:8888/"
```

### 4. Executar o pipeline

Abra um segundo terminal, mantendo o servidor web em execução:

```bash
python projeto3.py
```

### 5. Consultar os resultados

Após a execução, os arquivos Excel e SQLite estarão disponíveis no diretório `Arquivos_execucao`.



## 🎓 Contexto Acadêmico

Projeto desenvolvido no contexto da Pós-Graduação em Engenharia de Automação de Processos com Inteligência Artificial da Data Science Academy (DSA), com aplicação prática dos conceitos de Engenharia de Dados, Python e Automação de Processos.

## 👨‍💻 Autor

**Vinícius Magno Costa Russo**

Dados | Automação de Processos | Python | Business Intelligence | Engenharia de Dados

[GitHub](https://github.com/magnocr)

---

Transformando dados e processos em soluções que geram valor para o negócio.




