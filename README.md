# 🌦️ Wheater ETL Pipeline

Pipeline ETL em Python para coleta, transformação e armazenamento de dados meteorológicos em PostgreSQL, com foco em automação e preparação para orquestração com Apache Airflow.

Este projeto foi desenvolvido para demonstrar um fluxo real de engenharia de dados, desde a extração de dados externos até a carga em banco relacional para análise e exploração posterior.

--- 

## 📌 Índice

- [Sobre o projeto](#-sobre-o-projeto)
- [Arquitetura do pipeline](#-arquitetura-do-pipeline)
- [Stack tecnológica](#-stack-tecnológica)
- [Estrutura do projeto](#-estrutura-do-projeto)
- [Pré-requisitos](#-pré-requisitos)
- [Instalação e configuração](#-instalação-e-configuração)
- [Como executar](#-como-executar)
- [Detalhamento do ETL](#-detalhamento-do-etl)
- [Airflow](#-airflow)
- [Segurança](#-segurança)
- [Próximos passos](#-próximos-passos)
- [Autor](#-autor)

---

## 🎯 Sobre o projeto

O objetivo deste projeto é automatizar a coleta de dados climáticos da cidade de Luanda e disponibilizar essas informações em um formato estruturado, limpo e pronto para análise.

O fluxo atual inclui:

- Extração dos dados da API OpenWeather
- Transformação e normalização dos campos
- Carga em banco PostgreSQL
- Estrutura preparada para evolução para orquestração com Airflow

Esse tipo de pipeline é útil para cenários de Data Engineering, análise exploratória, dashboards e integração com ferramentas de BI.

---

## 🏗️ Arquitetura do pipeline

<p align="center">
  <img src="docs/arquitetura_de_dados.png" alt="Arquitetura do Pipeline ETL" width="100%">
</p>

O pipeline foi desenhado em uma arquitetura modular dividida em três pilares principais:

1. **Source:** Consumo de dados meteorológicos via requisições HTTP REST na API OpenWeather.
2. **Process & Flow (ETL):** Extração e sanitização via scripts Python, com suporte do Pandas para normalização de coleções JSON em estruturas tabulares.
3. **Storage & Infra:** Persistência em banco PostgreSQL, com possibilidade de evolução para orquestração via Apache Airflow.

Essa estrutura permite organizar melhor a coleta, o processamento e o carregamento dos dados, mantendo o projeto escalável e fácil de evoluir.

---

## 🧱 Stack tecnológica

- Python 3.14+
- [uv](https://github.com/astral-sh/uv) para gestão do ambiente e dependências
- Pandas para manipulação e transformação dos dados
- Requests para consumo da API externa
- SQLAlchemy para conexão com banco de dados
- Psycopg2 para integração com PostgreSQL
- python-dotenv para gerenciamento de variáveis de ambiente
- Docker e PostgreSQL para ambiente local de banco
- Apache Airflow (planejado para orquestração futura)

---

## 📁 Estrutura do projeto

```text
Wheater/
├── .gitignore
├── .python-version
├── README.md
├── main.py
├── pyproject.toml
├── uv.lock
├── processo.md
├── config/
│   ├── .env.example
│   └── .env
├── data/
│   ├── .gitkeep
│   └── weather_data.json
├── docs/
│   ├── ComandosDocker.md
│   └── arquitetura_de_dados.png
├── notebook/
│   └── analises_wheater.ipynb
├── src/
│   ├── extract_data.py
│   ├── load.py
│   ├── test.py
│   ├── transform_data.py
│   └── wheater/
│       └── __init__.py
└── .venv/
```

---

## ✅ Pré-requisitos

Antes de rodar o projeto, você precisa ter instalado:

- Python 3.14+
- [uv](https://github.com/astral-sh/uv)
- Docker e Docker Compose
- PostgreSQL em execução localmente ou via container
- Chave da API do OpenWeatherMap

---

## ⚙️ Instalação e configuração

1. Clone o repositório:

```bash
git clone <url-do-repositorio>
cd Wheater
```

2. Crie o ambiente virtual com uv:

```bash
uv sync
```

3. Copie o arquivo de exemplo de variáveis de ambiente:

```bash
cp config/.env.example config/.env
```

4. Preencha o arquivo `config/.env` com suas credenciais:

```env
API_KEY=sua_api_key_aqui
user=postgres
password=sua_senha
database=weather_db
```

> Importante: nunca versionar chaves reais, senhas ou dados sensíveis no GitHub.

---

## ▶️ Como executar

No diretório do projeto, execute:

```bash
python main.py
```

Esse comando executa o pipeline completo:

- extração da API
- transformação dos dados
- carga no PostgreSQL

---

## 🔍 Detalhamento do ETL

### 1. Extract

O módulo [src/extract_data.py](src/extract_data.py) acessa a API do OpenWeather e salva a resposta em JSON dentro da pasta `data/`.

Funções principais:

- consulta da API com requests
- validação do código HTTP
- persistência do JSON bruto

### 2. Transform

O módulo [src/transform_data.py](src/transform_data.py) lê o JSON, normaliza os campos e converte dados aninhados em colunas tabulares com Pandas.

Entre as transformações principais:

- extração da chave `weather`
- renomeação de colunas para nomes mais legíveis
- remoção de campos redundantes
- conversão de timestamps para timezone de África/Luanda

### 3. Load

O módulo [src/load.py](src/load.py) conecta ao PostgreSQL e grava o DataFrame em uma tabela, usando `to_sql` com `if_exists="append"`.

Isso permite que os dados sejam persistidos para consulta posterior em SQL ou ferramentas analíticas.

---

## 🛠️ Airflow

O pipeline é orquestrado com Apache Airflow, que automatiza todo o fluxo ETL através da DAG `weather_pipeline`, executada de hora em hora.

### DAG `weather_pipeline`

| Propriedade | Valor |
|---|---|
| **ID da DAG** | `weather_pipeline` |
| **Agendamento** | `0 * * * *` (a cada hora, no minuto 0) |
| **Interface** | `http://localhost:8080` |

As tarefas são executadas em sequência, e cada uma só começa depois de a anterior terminar com sucesso:

```text
extrair  →  transformar  →  carregar
```

| Tarefa | O que faz |
|---|---|
| `extrair` | Consulta a API do OpenWeather e guarda a resposta em JSON |
| `transformar` | Normaliza o JSON e converte os campos em colunas tabulares com Pandas |
| `carregar` | Grava os dados tratados na tabela do PostgreSQL |

<p align="center">
  <img src="docs/dag.png" alt="DAG weather_pipeline no Airflow com as tarefas executadas com sucesso" width="100%">
</p>

### Monitorização

Pela interface do Airflow é possível acompanhar:

- o estado de cada tarefa (sucesso, falha ou em execução)
- a data da última execução e da próxima execução agendada
- a duração de cada execução, com o tempo em fila e o tempo de processamento
- as execuções e tarefas com falha
- os logs de cada tarefa, para diagnosticar erros
- o calendário de execuções e o código da DAG

### Como executar com Airflow

1. Suba os serviços com Docker:

```bash
docker compose up -d
```

2. Abra `http://localhost:8080` no navegador.
3. Ative a DAG `weather_pipeline` no interruptor ao lado do nome.
4. A DAG passa a correr de hora em hora. Para testar de imediato, use o botão **Gatilho** (trigger).

### Evolução da DAG

Tarefas previstas para as próximas versões:

- `quality_checks`: validações de qualidade dos dados antes da carga
- `notify_alerts`: alertas em caso de falha

---

## 🔐 Segurança

Para manter o projeto seguro:

- o arquivo `.env` fica localmente e não entra no Git
- o repositório usa regras em [.gitignore](.gitignore) para ignorar arquivos sensíveis
- dados da API, senhas e credenciais do banco nunca devem ser expostos no código
- em produção, é ideal usar secret manager como AWS Secrets Manager, GCP Secret Manager ou HashiCorp Vault

> Nunca commitar chaves de API, senhas ou arquivos com dados sensíveis.

---

## 📈 Próximos passos

- implementar DAG no Airflow
- configurar execução agendada por hora
- adicionar validações de qualidade de dados
- criar esquema de analytics e tabela final organizada
- preparar o projeto para múltiplas cidades ou regiões
- criar dashboards para visualização dos dados climáticos

---

## 👤 Autor

Desenvolvido por Samuel Afonso Data Eng Junior

---

## 📝 Observação

Este README foi estruturado com foco em clareza, profissionalismo e apresentação para GitHub, mantendo o projeto fácil de entender tanto para uso local quanto para evolução com pipeline orquestrado.
