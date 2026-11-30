
# 🔐 Secure File Automation | Python

## 📌 Visão Geral

Este projeto apresenta o desenvolvimento de uma solução de Automação de Processos com Python, voltada para o gerenciamento, backup, movimentação, criptografia e recuperação de arquivos.

A solução automatiza a identificação de arquivos CSV em diferentes diretórios, centraliza as informações em arquivos ZIP, aplica mecanismos de criptografia e permite a recuperação dos dados utilizando uma chave de segurança.

O projeto foi desenvolvido de forma incremental, demonstrando a evolução de uma rotina simples de backup até uma aplicação com interface gráfica, proteção de dados e registro de informações do ambiente de execução.

## 🎯 Objetivos do Projeto

- Automatizar a busca de arquivos em diretórios e subdiretórios.
- Automatizar a criação de backups.
- Centralizar e organizar arquivos.
- Implementar mecanismos de criptografia.
- Proteger o conteúdo de informações sensíveis.
- Permitir a recuperação de arquivos criptografados.
- Melhorar a rastreabilidade dos backups.
- Registrar informações do ambiente de execução.
- Desenvolver uma interface gráfica para facilitar a utilização da solução.

## 💼 Contexto de Negócio

Empresas de diferentes segmentos trabalham diariamente com grandes volumes de arquivos, relatórios, bases de dados e documentos operacionais.

A realização manual de backups e movimentações de arquivos pode gerar riscos operacionais, como perda de informações, sobrescrita de arquivos, exposição de dados sensíveis e falta de rastreabilidade.

Este projeto propõe uma solução automatizada para apoiar o gerenciamento dessas informações, contribuindo para responder desafios como:

- Como reduzir o esforço operacional na realização de backups?
- Como proteger o conteúdo dos arquivos armazenados?
- Como manter um histórico de backups sem sobrescrever arquivos anteriores?
- Como recuperar informações previamente criptografadas?
- Como facilitar a execução de processos automatizados por usuários sem conhecimento em programação?

## 🛠️ Tecnologias e Bibliotecas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento e automação dos processos |
| OS | Navegação, busca e gerenciamento de diretórios |
| Shutil | Movimentação de arquivos |
| Zipfile | Criação e extração de arquivos ZIP |
| Datetime | Identificação temporal dos backups |
| Cryptography | Criptografia e descriptografia de informações |
| Fernet | Criptografia simétrica autenticada |
| Tkinter | Desenvolvimento da interface gráfica |
| Platform | Coleta de informações do sistema operacional |
| Getpass | Identificação do usuário do ambiente |

## 🏗️ Arquitetura da Solução

A solução contempla dois fluxos complementares: criação de backups protegidos e recuperação de arquivos.

### Fluxo de Backup

```text
      Diretório de Origem
               |
               v
      Busca de Arquivos CSV
               |
               v
     Leitura dos Arquivos
               |
               v
     Criptografia dos Dados
               |
               v
       Criação do ZIP
               |
               v
  Identificação por Data e Hora
               |
               v
      Diretório de Destino
               |
               v
  Registro do Ambiente de Execução
```

### Fluxo de Recuperação

```text
      Diretório de Backup
               |
               v
  Identificação do ZIP Mais Recente
               |
               v
     Carregamento da Chave
               |
               v
        Descompactação
               |
               v
       Descriptografia
               |
               v
      Arquivos Restaurados
```

## ⚙️ Evolução do Projeto

O projeto foi estruturado em seis scripts, representando diferentes etapas de desenvolvimento e incorporação de funcionalidades.

### Versão 1 — Automação de Backup

Arquivo: `projeto2-v1.py`

Implementação inicial do processo automatizado de backup.

Principais funcionalidades:

- Busca recursiva de arquivos CSV.
- Identificação de arquivos em diferentes subdiretórios.
- Agrupamento dos arquivos em um arquivo ZIP.
- Movimentação do backup para o diretório de destino.
- Criação automática do diretório de destino, quando necessário.
- Notificações de sucesso e erro.
- Tratamento de exceções.

Bibliotecas utilizadas: OS, Shutil, Zipfile e Tkinter.

**Valor para o negócio:** redução de atividades manuais relacionadas à localização, organização e armazenamento de arquivos.

### Versão 2 — Histórico e Rastreabilidade

Arquivo: `projeto2-v2.py`

Implementação de uma estratégia de nomenclatura dinâmica dos arquivos de backup, utilizando data e hora de execução.

Padrão utilizado:

`backup_YYYYMMDD_HHMMSS.zip`

Exemplo:

`backup_20261121_095123.zip`

Principais funcionalidades:

- Identificação temporal dos backups.
- Organização cronológica dos arquivos.
- Redução do risco de sobrescrita de backups anteriores.
- Manutenção do histórico de arquivos gerados.

Biblioteca incorporada: Datetime.

**Valor para o negócio:** melhoria da rastreabilidade, organização das informações e identificação de diferentes execuções do processo.

### Versão 3 — Criptografia de Dados

Arquivo: `projeto2-v3.py`

Implementação de criptografia simétrica autenticada utilizando Fernet, da biblioteca Cryptography.

Principais funcionalidades:

- Geração de uma chave de criptografia.
- Leitura dos arquivos em formato binário.
- Criptografia do conteúdo dos arquivos CSV.
- Armazenamento dos conteúdos criptografados em um arquivo ZIP.
- Movimentação do backup para o diretório de destino.

A criptografia é aplicada ao conteúdo dos arquivos antes de sua inclusão no ZIP.

Nesta versão, a chave é gerada a cada execução e não é armazenada de forma persistente. Essa limitação é tratada na versão seguinte.

Biblioteca incorporada: Cryptography.

**Valor para o negócio:** proteção do conteúdo das informações armazenadas, reduzindo o risco de leitura não autorizada dos dados.

### Versão 4.1 — Gerenciamento da Chave de Criptografia

Arquivo: `projeto2-v4.1.py`

Evolução do processo de criptografia por meio da geração, armazenamento e reutilização da chave de segurança.

Principais funcionalidades:

- Verificação da existência de uma chave.
- Geração automática da chave, quando necessário.
- Armazenamento da chave em arquivo local.
- Carregamento e reutilização da chave existente.
- Criação de backups criptografados.

Arquivo utilizado:

`chave.key`

A persistência da chave permite que os arquivos criptografados sejam posteriormente recuperados.

A chave deve ser armazenada em local protegido e não deve ser compartilhada ou versionada no GitHub.

**Valor para o negócio:** viabilização da recuperação de informações protegidas e continuidade do processo de backup entre diferentes execuções.

### Versão 4.2 — Recuperação de Dados

Arquivo: `projeto2-v4.2.py`

Implementação do processo de recuperação dos arquivos previamente criptografados.

Principais funcionalidades:

- Busca de arquivos ZIP no diretório de backup.
- Identificação automática do arquivo ZIP mais recente.
- Seleção baseada na data de modificação do arquivo.
- Carregamento da chave de criptografia.
- Descompactação do backup.
- Descriptografia dos arquivos CSV.
- Armazenamento dos arquivos recuperados em um diretório específico.

A recuperação depende da utilização da mesma chave empregada durante a criptografia.

O backup selecionado também deve conter arquivos criptografados compatíveis com essa chave.

**Valor para o negócio:** recuperação de informações armazenadas em backups protegidos, apoiando estratégias de continuidade operacional.

### Versão 5 — Interface Gráfica e Registro do Ambiente

Arquivo: `projeto2-v5.py`

Desenvolvimento de uma interface gráfica para facilitar a execução do processo automatizado de backup.

Principais funcionalidades:

- Interface gráfica desenvolvida com Tkinter.
- Seleção interativa do diretório de origem.
- Busca automática de arquivos CSV.
- Criptografia do conteúdo dos arquivos.
- Geração de backups identificados por data e hora.
- Armazenamento direto no diretório de destino.
- Notificações de sucesso e erro.
- Registro de informações do ambiente de execução.

Bibliotecas incorporadas: Platform e Getpass.

**Valor para o negócio:** redução da barreira técnica para utilização da automação, permitindo que usuários executem o processo de backup por meio de uma interface gráfica.

## 📊 Comparativo das Versões

| Funcionalidade | V1 | V2 | V3 | V4.1 | V4.2 | V5 |
|---|---|---|---|---|---|---|
| Busca recursiva de CSV | ✓ | ✓ | ✓ | ✓ | - | ✓ |
| Criação de ZIP | ✓ | ✓ | ✓ | ✓ | - | ✓ |
| Movimentação do backup | ✓ | ✓ | ✓ | ✓ | - | - |
| Identificação por data e hora | - | ✓ | ✓ | ✓ | - | ✓ |
| Criptografia | - | - | ✓ | ✓ | - | ✓ |
| Persistência da chave | - | - | - | ✓ | - | ✓ |
| Recuperação de arquivos | - | - | - | - | ✓ | - |
| Descriptografia | - | - | - | - | ✓ | - |
| Interface gráfica de seleção | - | - | - | - | - | ✓ |
| Registro do ambiente | - | - | - | - | - | ✓ |

A versão 5 representa a evolução do processo de criação de backups. A recuperação dos arquivos permanece como uma rotina complementar, implementada na versão 4.2.

## 📝 Registro de Informações e Rastreabilidade

A versão 5 implementa a geração de um arquivo denominado:

`log.txt`

O arquivo registra informações relacionadas ao ambiente em que a automação foi executada:

- Sistema operacional.
- Versão do sistema operacional.
- Arquitetura do sistema.
- Nome do computador.
- Plataforma.
- Usuário responsável pela execução.

Essas informações auxiliam na identificação do ambiente utilizado e podem apoiar atividades de diagnóstico técnico.

A identificação temporal de cada backup também contribui para a rastreabilidade dos arquivos gerados.

O registro atual é sobrescrito a cada geração. A implementação de logs históricos, utilizando a biblioteca logging, constitui uma oportunidade de evolução do projeto.

## 🔒 Segurança da Informação

O projeto utiliza criptografia simétrica autenticada por meio do Fernet.

Nesse modelo, a mesma chave é utilizada para criptografar e descriptografar os dados.

```text
Arquivo Original
       |
       v
Chave de Criptografia
       |
       v
Conteúdo Criptografado
       |
       v
Armazenamento em Backup
       |
       v
Chave de Criptografia
       |
       v
Arquivo Recuperado
```

Boas práticas relacionadas à solução:

- Não compartilhar chaves de criptografia.
- Não versionar arquivos contendo informações sensíveis.
- Armazenar as chaves em ambientes protegidos.
- Utilizar dados fictícios para demonstrações públicas.
- Controlar o acesso aos diretórios de backup.
- Preservar a chave necessária para recuperação dos arquivos.

A criptografia protege o conteúdo dos arquivos CSV. Os nomes dos arquivos e os metadados do ZIP não são criptografados por esta implementação.

## 📁 Estrutura do Projeto

```text
projeto_2_secure-file-automation/
|
|-- README.md
|-- requirements.txt
|
|-- projeto2-v1.py
|-- projeto2-v2.py
|-- projeto2-v3.py
|-- projeto2-v4.1.py
|-- projeto2-v4.2.py
|-- projeto2-v5.py
|
|-- origem/
|-- destino/
|-- restaurado/
|
|-- chave.key
|-- log.txt
```

### Diretórios

| Diretório | Finalidade |
|---|---|
| origem | Arquivos CSV utilizados como entrada |
| destino | Armazenamento dos backups gerados |
| restaurado | Armazenamento dos arquivos recuperados |

Os arquivos de backup, chaves de criptografia, logs locais e dados restaurados são artefatos de execução e não devem ser publicados no repositório.

## 🚀 Como Executar o Projeto

### 1. Pré-requisitos

- Python 3.13 (versão de referência do projeto)
- Pip
- Tkinter
- Cryptography

### 2. Criar um ambiente virtual

```powershell
python -m venv .venv
```

### 3. Ativar o ambiente virtual no Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### 5. Configurar os diretórios

Criar os diretórios:

- origem
- destino
- restaurado

Adicionar arquivos CSV de teste ao diretório de origem.

Na implementação atual, os caminhos dos diretórios estão definidos diretamente nos scripts. É necessário ajustá-los de acordo com o ambiente utilizado.

### 6. Executar a aplicação de backup

```powershell
python projeto2-v5.py
```

A aplicação abrirá uma interface gráfica para seleção do diretório de origem.

Após selecionar o diretório, o sistema realizará a busca dos arquivos CSV, a criptografia e a geração do backup.

### 7. Recuperar os arquivos

```powershell
python projeto2-v4.2.py
```

O sistema identificará o arquivo ZIP mais recente, carregará a chave de criptografia e realizará a recuperação dos arquivos.

Para executar a recuperação corretamente, utilize um diretório de restauração vazio e um backup criptografado com a mesma chave.

Execute os scripts a partir do diretório do projeto, pois a chave de criptografia é referenciada por um caminho relativo.

## 📤 Resultados do Processamento

A solução contempla a geração dos seguintes artefatos:

| Arquivo | Finalidade |
|---|---|
| backup_YYYYMMDD_HHMMSS.zip | Armazenamento dos arquivos de backup |
| chave.key | Chave utilizada na criptografia e descriptografia |
| log.txt | Registro de informações do ambiente |
| Arquivos CSV restaurados | Resultado do processo de recuperação |

## 📈 Valor Agregado ao Negócio

A solução demonstra o potencial da Automação de Processos com Python para:

- Redução de atividades manuais e repetitivas.
- Padronização das rotinas de backup.
- Melhoria da eficiência operacional.
- Redução do risco de perda de informações.
- Proteção do conteúdo de dados sensíveis.
- Melhoria da rastreabilidade dos arquivos.
- Apoio à continuidade operacional.
- Democratização do acesso a processos automatizados.
- Redução da dependência de operações manuais.

Esses benefícios representam o potencial de aplicação da solução em ambientes corporativos, não resultados quantitativos mensurados.


## 🎓 Créditos e Contexto Acadêmico

Projeto desenvolvido como atividade prática da formação em Automação de Processos e Engenharia de Dados com Python, Excel e IA, da Data Science Academy (DSA).

O projeto integra meu portfólio de desenvolvimento técnico e profissional nas áreas de Automação de Processos, Engenharia de Dados e Python.

Referência: [Data Science Academy](https://www.datascienceacademy.com.br/)

## 👨‍💻 Portfólio

Vinícius Magno Costa Russo

Dados | Automação de Processos | Python | Business Intelligence

---

Transformando dados e processos em soluções que geram valor para o negócio.




