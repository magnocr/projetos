
# 📊 E-commerce Data Pipeline | Python & Excel

## 📌 Visão Geral

Este projeto apresenta o desenvolvimento de um pipeline de Engenharia de Dados aplicado ao segmento de e-commerce, utilizando Python para extração, processamento, transformação e análise de dados comerciais, com geração automatizada de relatórios em Excel.

A solução transforma dados brutos em informações estruturadas, permitindo análises de vendas, lucratividade, comportamento de clientes e desempenho comercial por região e subcategoria de produtos.

O projeto demonstra como a integração entre Python e Excel pode contribuir para a automação de processos analíticos, reduzindo atividades manuais e apoiando a tomada de decisão orientada por dados.

## 🎯 Objetivos do Projeto

- Automatizar o processamento de dados comerciais.
- Realizar análise exploratória de dados (EDA).
- Construir pipelines de transformação e agregação de dados.
- Identificar clientes com maior volume financeiro de compras.
- Analisar o desempenho de vendas por região e subcategoria.
- Calcular indicadores de lucratividade.
- Automatizar a geração de relatórios gerenciais em Excel.
- Padronizar o processamento das informações.

## 💼 Contexto de Negócio

Empresas de e-commerce trabalham diariamente com grandes volumes de informações relacionadas a vendas, produtos, clientes e resultados financeiros.

A consolidação manual dessas informações em planilhas pode aumentar o tempo operacional, dificultar a padronização das análises e elevar o risco de erros.

Este projeto propõe uma solução de processamento automatizado capaz de transformar uma base de dados comercial em relatórios analíticos, contribuindo para responder perguntas como:

- Quais subcategorias apresentam maior média de vendas e lucro?
- Qual é a variabilidade dos resultados comerciais?
- Quem são os 20 clientes com maior volume financeiro de compras?
- Como as vendas se comportam entre diferentes regiões?
- Quais clientes apresentam os melhores indicadores de lucratividade?

## 🛠️ Tecnologias e Bibliotecas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento dos pipelines de dados |
| Pandas | Manipulação, transformação e agregação de dados |
| NumPy | Operações numéricas e identificação de valores únicos |
| XLRD | Leitura de arquivos Excel no formato .xls |
| OpenPyXL | Geração de relatórios no formato .xlsx |
| Jupyter Notebook | Desenvolvimento e análise interativa |
| Watermark | Identificação do ambiente de desenvolvimento |
| Microsoft Excel | Entrada de dados e disponibilização dos relatórios |

## 🏗️ Arquitetura da Solução

O projeto utiliza uma abordagem baseada em ETL (Extract, Transform and Load).

```text
Fonte de Dados - Excel (.xls)
              |
              v
     Extração dos Dados
              |
              v
    Análise Exploratória
              |
              v
   Processamento dos Dados
              |
              v
    5 Pipelines Analíticos
              |
              v
    Consolidação dos Dados
              |
              v
 Relatório Gerencial (.xlsx)
```

### Extract — Extração

- Leitura da base de dados em Excel.
- Conversão dos dados em DataFrame.
- Identificação da estrutura e dos tipos de dados.

### Transform — Transformação

- Análise exploratória dos dados.
- Aplicação de filtros.
- Agrupamento e agregação de informações.
- Cruzamento de tabelas.
- Cálculo de indicadores estatísticos e comerciais.
- Reestruturação dos dados.

### Load — Carga

- Consolidação dos resultados.
- Exportação dos cinco pipelines.
- Geração de um arquivo Excel com múltiplas abas.

## ⚙️ Etapas do Processamento

### Pipeline 1 — Estatísticas de Vendas e Lucro

Construção de indicadores estatísticos por subcategoria de produtos.

Principais operações:

- Média de vendas.
- Média de lucro.
- Desvio padrão de vendas.
- Desvio padrão de lucro.
- Diferença entre média e desvio padrão.
- Cruzamento de tabelas intermediárias.

Técnicas utilizadas: Pivot Table, Merge e agregações estatísticas.

Valor para o negócio: compreender o desempenho comercial e a variabilidade dos resultados por subcategoria.

### Pipeline 2 — Análise dos Principais Clientes

Identificação dos 20 clientes com maior valor total de compras e análise de suas vendas médias por região e subcategoria.

Principais operações:

- Agrupamento de vendas por cliente.
- Classificação dos clientes.
- Seleção dos 20 principais clientes.
- Filtragem da base de dados.
- Construção de tabelas dinâmicas por região.

Técnicas utilizadas: Pivot Table, Sort Values, Head e Isin.

Valor para o negócio: apoiar estratégias comerciais, segmentação de clientes e identificação de oportunidades de relacionamento.

### Pipeline 3 — Desempenho Comercial Regional

Análise das vendas por subcategoria dos 20 principais clientes da região Central.

Principais operações:

- Agrupamento de vendas por região e cliente.
- Filtragem regional.
- Identificação dos principais clientes.
- Consolidação das vendas por subcategoria.
- Classificação dos resultados.

Técnicas utilizadas: Pivot Table, filtros condicionais, Sum e Sort Values.

Valor para o negócio: identificar oportunidades comerciais e compreender o desempenho de produtos em uma região específica.

### Pipeline 4 — Indicadores de Lucratividade

Construção de uma base analítica contendo indicadores financeiros por região e cliente.

Principais indicadores:

- Total de vendas.
- Total de lucro.
- Margem de lucro sobre vendas.
- Desempenho financeiro por cliente e região.

Fórmula utilizada:

Margem de Lucro = Lucro / Vendas

Técnicas utilizadas: GroupBy, Agg, cálculos vetorizados e ordenação de dados.

Valor para o negócio: identificar clientes e regiões com melhores resultados financeiros, considerando não apenas o volume de vendas, mas também a rentabilidade.

### Pipeline 5 — Reestruturação dos Dados

Transformação da estrutura dos dados por meio do empilhamento de informações.

Principais operações:

- Reorganização de DataFrames.
- Transformação de colunas em registros.
- Manipulação da estrutura dos dados.

Técnicas utilizadas: Stack e Unstack.

Valor para o negócio: preparar informações para diferentes formatos de análise, processamento e integração.

## 📁 Fonte de Dados

O projeto utiliza a base Sample Superstore, disponibilizada pela comunidade Tableau.

A base contém informações relacionadas a:

- Clientes.
- Produtos.
- Categorias e subcategorias.
- Regiões.
- Vendas.
- Lucro.

Fonte:

[Tableau - Sample Superstore Dataset](https://community.tableau.com/s/question/0D54T00000CWeX8SAL/sample-superstore-sales-excelxls)

## 📤 Resultado Final

O processamento gera um arquivo Excel denominado:

`df_dsa_report.xlsx`

O arquivo consolida os resultados dos cinco pipelines em diferentes abas.

| Aba | Conteúdo |
|---|---|
| Report1 | Estatísticas de vendas e lucro |
| Report2 | Análise dos principais clientes por região |
| Report3 | Desempenho comercial da região Central |
| Report4 | Indicadores de vendas e lucratividade |
| Report5 | Reestruturação dos dados |

A geração automatizada do relatório permite repetir o processamento sempre que uma nova base compatível estiver disponível.

## 🚀 Como Executar o Projeto

### 1. Pré-requisitos

- Python 3.13 (versão de referência do projeto)
- Pip
- Jupyter Notebook

### 2. Criar um ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual no Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Executar o Jupyter Notebook

```bash
jupyter notebook
```

### 6. Processar os dados

Abra o arquivo `Projeto1.ipynb` e execute as células sequencialmente.

O arquivo `dataset.xls` deve estar no mesmo diretório de trabalho do Notebook.

Ao final do processamento, será gerado o relatório consolidado em Excel.

## 📈 Valor Agregado ao Negócio

A solução demonstra o potencial da Engenharia de Dados e da Automação de Processos para:

- Redução de atividades manuais e repetitivas.
- Padronização do processamento de informações.
- Aumento da eficiência operacional.
- Maior consistência dos relatórios gerenciais.
- Identificação de oportunidades comerciais.
- Monitoramento de indicadores financeiros.
- Apoio à tomada de decisão baseada em dados.
- Reutilização de rotinas de processamento.


## 🎓 Créditos e Contexto Acadêmico

Projeto desenvolvido como atividade prática da formação em Automação de Processos e Engenharia de Dados com Python, Excel e IA, da Data Science Academy (DSA).

O projeto integra meu portfólio de desenvolvimento técnico e profissional nas áreas de Engenharia de Dados, Data Analytics e Automação de Processos.

Referência: [Data Science Academy](https://www.datascienceacademy.com.br/)

## 👨‍💻 Portfólio

Vinícius Magno Costa Russo

Dados | Automação de Processos | Python | Business Intelligence

---

Transformando dados e processos em soluções que geram valor para o negócio.




