# Web Automation and Data Extraction with Python and Selenium

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.34.2-43B02A?logo=selenium&logoColor=white)
![CSV](https://img.shields.io/badge/Output-CSV-blue)
![Conda](https://img.shields.io/badge/Environment-Conda-44A833)

[English](#english) | [Português](#português)

## English

### Project overview

This educational project demonstrates web automation and data extraction using Python and Selenium WebDriver. It automates browser navigation, extracts laptop product titles from Amazon search results, applies basic text filtering, and exports the collected data to structured CSV files.

The project explores foundational data engineering concepts, particularly data extraction, transformation through filtering, and loading into local files.

### Technologies and skills

- Python 3.13 and Selenium 4.34.2
- Google Chrome and Selenium WebDriver
- XPath selectors and explicit waits (`WebDriverWait`)
- HTML element extraction using `textContent`
- List comprehensions and conditional filtering
- CSV file generation with UTF-8 encoding
- Browser resource cleanup using `try/finally`
- Dependency management with Conda and pip

### Project structure

```text
python-selenium-web-scraping/
├── hello.py
├── web_scraping_1.py
├── web_scraping_2.py
├── laptops_1.csv
├── laptops_2.csv
├── requirements.txt
└── README.md
```

### Script descriptions

| File | Description |
| --- | --- |
| `hello.py` | Opens the Selenium website in Chrome and closes the browser. A basic WebDriver connectivity test. |
| `web_scraping_1.py` | Searches Amazon for `laptop`, extracts matching product titles and saves them to `laptops_1.csv`. |
| `web_scraping_2.py` | Searches for `15 inch laptop`, retains titles containing `15` or `15.6`, and saves them to `laptops_2.csv`. |
| `laptops_1.csv` | Sample output from the general laptop search. |
| `laptops_2.csv` | Sample output from the filtered laptop search. |
| `requirements.txt` | Pinned Python dependencies required by the project. |

### Data extraction workflow

```mermaid
flowchart TD
    A[Initialize Chrome WebDriver] --> B[Open Amazon search results]
    B --> C[Wait for matching HTML elements]
    C --> D[Extract product titles using XPath and textContent]
    D --> E{Which script?}
    E -->|Script 1| F[Keep extracted titles]
    E -->|Script 2| G[Apply text filter]
    F --> H[Export data to CSV]
    G --> H
    H --> I[Print record count]
    I --> J[Close browser]
```

Both scraping scripts use an explicit wait of up to 10 seconds for matching elements to be present in the DOM. The `finally` block closes the browser when execution leaves the protected block, including when an extraction error occurs.

### Installation and execution

Prerequisites: Conda, Google Chrome, and internet access. Run the commands from the project directory. Rename the supplied `requirements(6).txt` to `requirements.txt` if necessary.

```bash
conda create --name dsaselenium python=3.13
conda activate dsaselenium
conda install pip
pip install -r requirements.txt
```

Run the scripts individually:

```bash
python hello.py
python web_scraping_1.py
python web_scraping_2.py
```

To deactivate the environment:

```bash
conda deactivate
```

### Results

| Output file | Product records in supplied sample |
| --- | ---: |
| `laptops_1.csv` | 22 |
| `laptops_2.csv` | 21 |

Both CSV files contain a single column, `Laptop Name`, with product titles. Files are written to the current working directory and overwritten on subsequent successful exports. Record counts may vary between executions.

### Limitations and future improvements

- The current implementation extracts titles only, not structured prices, ratings or specifications.
- The second script uses substring matching, which does not guarantee that a laptop has a 15-inch or 15.6-inch display.
- Pagination, deduplication, structured logging and automated tests are not implemented.
- Website layout changes, network errors or access restrictions may affect extraction.
- Future improvements could include reusable extraction functions, more precise filtering, data validation and configurable search parameters.

This project is intended for educational purposes. Respect website terms of use, applicable access restrictions and responsible request rates.

### Acknowledgments

Educational project based on the Data Science Academy (DSA) study materials for web automation and data engineering with Python and Selenium.

---

## Português

### Sobre o projeto

Este projeto educacional demonstra a automação web e a extração de dados utilizando Python e Selenium WebDriver. A solução automatiza a navegação no navegador, extrai títulos de notebooks dos resultados de busca da Amazon, aplica filtros textuais e exporta os dados coletados para arquivos CSV estruturados.

O projeto explora fundamentos de engenharia de dados, especialmente extração, transformação por meio de filtros e carga em arquivos locais.

### Tecnologias e competências

- Python 3.13 e Selenium 4.34.2
- Google Chrome e Selenium WebDriver
- Seletores XPath e esperas explícitas (`WebDriverWait`)
- Extração de elementos HTML utilizando `textContent`
- List comprehensions e filtros condicionais
- Geração de arquivos CSV com codificação UTF-8
- Encerramento do navegador utilizando `try/finally`
- Gerenciamento de dependências com Conda e pip

### Estrutura do projeto

```text
python-selenium-web-scraping/
├── hello.py
├── web_scraping_1.py
├── web_scraping_2.py
├── laptops_1.csv
├── laptops_2.csv
├── requirements.txt
└── README.md
```

### Descrição dos códigos

| Arquivo | Descrição |
| --- | --- |
| `hello.py` | Abre o site do Selenium no Chrome e encerra o navegador. Funciona como teste básico do WebDriver. |
| `web_scraping_1.py` | Pesquisa por `laptop` na Amazon, extrai os títulos dos produtos encontrados e salva os dados em `laptops_1.csv`. |
| `web_scraping_2.py` | Pesquisa por `15 inch laptop`, mantém os títulos que contêm `15` ou `15.6` e salva os dados em `laptops_2.csv`. |
| `laptops_1.csv` | Amostra dos dados extraídos na pesquisa geral de notebooks. |
| `laptops_2.csv` | Amostra dos dados extraídos na pesquisa com filtro textual. |
| `requirements.txt` | Dependências Python do projeto com versões definidas. |

### Fluxo de extração de dados

```mermaid
flowchart TD
    A[Inicializar Chrome WebDriver] --> B[Acessar resultados da Amazon]
    B --> C[Aguardar elementos HTML correspondentes]
    C --> D[Extrair títulos com XPath e textContent]
    D --> E{Qual script?}
    E -->|Script 1| F[Manter títulos extraídos]
    E -->|Script 2| G[Aplicar filtro textual]
    F --> H[Exportar dados para CSV]
    G --> H
    H --> I[Exibir quantidade de registros]
    I --> J[Encerrar navegador]
```

Os dois scripts de scraping utilizam uma espera explícita de até 10 segundos pela presença dos elementos correspondentes no DOM. O bloco `finally` encerra o navegador ao sair do bloco protegido, inclusive quando ocorre um erro durante a extração.

### Instalação e execução

Pré-requisitos: Conda, Google Chrome e acesso à internet. Execute os comandos no diretório do projeto. Caso necessário, renomeie o arquivo fornecido `requirements(6).txt` para `requirements.txt`.

```bash
conda create --name dsaselenium python=3.13
conda activate dsaselenium
conda install pip
pip install -r requirements.txt
```

Execute os scripts individualmente:

```bash
python hello.py
python web_scraping_1.py
python web_scraping_2.py
```

Para desativar o ambiente virtual:

```bash
conda deactivate
```

### Resultados obtidos

| Arquivo gerado | Registros de produtos na amostra fornecida |
| --- | ---: |
| `laptops_1.csv` | 22 |
| `laptops_2.csv` | 21 |

Os dois arquivos possuem uma única coluna, `Laptop Name`, contendo os títulos dos produtos. Os arquivos são gravados no diretório de trabalho atual e sobrescritos em novas exportações bem-sucedidas. A quantidade de registros pode variar entre execuções.

### Limitações e melhorias futuras

- A implementação atual extrai apenas títulos, sem estruturar preços, avaliações ou especificações técnicas.
- O segundo script utiliza correspondência textual, o que não garante que os notebooks tenham telas de 15 ou 15,6 polegadas.
- Paginação, remoção de duplicidades, logs estruturados e testes automatizados ainda não foram implementados.
- Alterações no HTML do site, falhas de conexão ou restrições de acesso podem afetar a extração.
- Como evolução, podem ser implementadas funções reutilizáveis, filtros mais precisos, validação de dados e parâmetros configuráveis de pesquisa.

Este projeto possui finalidade educacional. Devem ser respeitados os termos de uso do site, as restrições de acesso aplicáveis e limites responsáveis de requisições.

### Créditos

Projeto educacional baseado nos materiais de estudo da Data Science Academy (DSA) sobre automação web e engenharia de dados com Python e Selenium.
