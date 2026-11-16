# Comandos úteis do Docker para o projeto Weather

Este arquivo reúne atalhos práticos para trabalhar com o PostgreSQL e validar os dados dentro do container.

## 1. Verificar containers

```bash
docker ps -a
```

Lista todos os containers ativos e parados.

```bash
docker ps
```

Lista apenas os containers em execução.

---

## 2. Iniciar e parar containers

```bash
docker start nome_do_container
```

```bash
docker stop nome_do_container
```

```bash
docker restart nome_do_container
```

Exemplo para o container do PostgreSQL:

```bash
docker start meu-postgres
```

---

## 3. Entrar no terminal do container

```bash
docker exec -it nome_do_container bash
```

Se o container for PostgreSQL, normalmente funciona assim:

```bash
docker exec -it meu-postgres bash
```

Ou, se quiser entrar diretamente no cliente do PostgreSQL:

```bash
docker exec -it meu-postgres psql -U postgres
```

---

## 4. Ver logs do container

```bash
docker logs nome_do_container
```

```bash
docker logs -f nome_do_container
```

Para acompanhar em tempo real os logs de inicialização do banco.

---

## 5. Inspecionar container e rede

```bash
docker inspect nome_do_container
```

```bash
docker network ls
```

```bash
docker network inspect bridge
```

Esses comandos ajudam a verificar IP, portas e conexão entre containers.

---

## 6. Comandos úteis no PostgreSQL dentro do container

Entrar no banco:

```bash
docker exec -it meu-postgres psql -U postgres
```

Listar bancos:

```sql
\l
```

Listar tabelas:

```sql
\dt
```

Ver estrutura de uma tabela:

```sql
\d sp_weather
```

Ver quantas linhas existem:

```sql
SELECT COUNT(*) FROM sp_weather;
```

Selecionar algumas linhas:

```sql
SELECT * FROM sp_weather LIMIT 10;
```

Ver colunas da tabela:

```sql
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'sp_weather';
```

---

## 7. Criar usuário e permissões

```sql
CREATE USER dataengenier WITH PASSWORD '1234';
```

```sql
GRANT ALL PRIVILEGES ON DATABASE weather_db TO dataengenier;
```

```sql
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO dataengenier;
```

> Importante: em ambiente real, nunca use senhas em texto puro no repositório. Prefira variáveis de ambiente ou secret manager.

---

## 8. Exportar e inspecionar dados do banco

Ver o conteúdo em formato texto:

```sql
SELECT * FROM sp_weather ORDER BY datatime DESC LIMIT 20;
```

Exportar como CSV pela linha de comando do container:

```bash
docker exec -it meu-postgres psql -U postgres -d weather_db -c "COPY sp_weather TO STDOUT WITH CSV HEADER" > dados_clima.csv
```

Para salvar o resultado localmente no host.

---

## 9. Verificar se os dados da aplicação chegaram ao banco

```bash
docker exec -it meu-postgres psql -U postgres -d weather_db -c "SELECT * FROM sp_weather LIMIT 5;"
```

Ou via SQL interativo:

```sql
SELECT * FROM sp_weather LIMIT 5;
```

---

## 10. Atalhos práticos

```bash
docker start meu-postgres

docker exec -it meu-postgres psql -U postgres -d weather_db
```

```bash
docker logs -f meu-postgres
```

```bash
docker exec -it meu-postgres bash
```

Esses comandos são os mais úteis quando você está desenvolvendo e precisando validar rapidamente a carga dos dados meteorológicos.
