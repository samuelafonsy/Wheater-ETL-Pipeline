# 🌦️ Wheater ETL Pipeline

Projeto de pipeline ETL em Python para coleta, transformação e armazenamento de dados meteorológicos em PostgreSQL. A ideia central é extrair informações da API OpenWeather, padronizar os campos para uso analítico e preparar a base para escalabilidade com orquestração via Apache Airflow.

Este projeto foi desenvolvido com foco em automação, organização e preparação para pipelines de dados em ambientes de produção e análise.

---

## 🎯 Objetivo do projeto

O objetivo deste pipeline é automatizar a coleta de dados climáticos da cidade de Luanda e disponibilizar esses dados em um formato pronto para análise e integração com ferramentas de BI, dashboards e orquestração de fluxos de dados.

O fluxo atual cobre:

- Extração dos dados da API OpenWeather
- Transformação e normalização dos campos
- Carga em banco PostgreSQL
- Estrutura pronta para expansão com Airflow

---

## 🧱 Stack tecnológica

- Python 3.14+
- [uv](https://github.com/astral-sh/uv) para gestão de dependências e ambiente
- Pandas para transformação e manipulação dos dados
- SQLAlchemy para conexões com banco de dados
- Psycopg2 para integração com PostgreSQL
- Requests para consumir a API externa
- python-dotenv para variáveis de ambiente
- Apache Airflow (planejado para orquestração futura)

---

## 📁 Estrutura do projeto

```text
Wheater/
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
├── main.py
├── processo.md
├── uv.lock
├── config/
│   └── .env.example
├── data/
│   └── weather_data.json
├── docs/
│   └── ComandosDocker.md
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

## ⚙️ Como executar

1. Crie o ambiente local com `uv`:

```bash
uv sync
```

2. Copie o arquivo de exemplo de variáveis de ambiente:

```bash
cp config/.env.example config/.env
```

3. Preencha os valores necessários no arquivo `config/.env`:

```env
API_KEY=sua_api_key_aqui
user=postgres
password=sua_senha
database=weather_db
```

4. Execute o pipeline:

```bash
python main.py
```

---

## 🔐 Segurança e boas práticas

Este projeto não deve armazenar segredos diretamente no GitHub. Por isso:

- o arquivo `config/.env` deve ficar localmente em sua máquina
- o repositório usa regras em `.gitignore` para ignorar arquivos sensíveis
- o projeto também pode evoluir para uso de secret manager em produção, como AWS Secrets Manager, GCP Secret Manager ou Vault

> Importante: nunca commitar chaves de API, senhas, credenciais de banco ou dados privados.

---

## 🛠️ Orquestração com Airflow

A estrutura atual já está preparada para evoluir para um fluxo orquestrado com Apache Airflow. A ideia é migrar o pipeline para DAGs no futuro, com etapas como:

- `extract_weather_data`
- `transform_weather_data`
- `load_weather_data`
- `quality_checks`
- `notify_alerts`

Essa abordagem permite:

- execução agendada
- recuperação de falhas
- monitoramento de jobs
- integração com outros fluxos de dados

---

## 📈 Próximos passos

- implementar DAG do Airflow para agendamento
- adicionar validações de qualidade de dados
- criar tabelas em schema de analytics
- registrar logs e métricas de execução
- separar ambiente de desenvolvimento e produção
- configurar pipeline para múltiplas cidades ou regiões

---

## 👤 Autor

Desenvolvido por Samuel Afonso.

---

## 📝 Observação

Este README foi estruturado para apresentar o projeto de forma clara para GitHub, com foco em profissionalismo, documentação técnica e preparação para expansão com orquestração de dados.