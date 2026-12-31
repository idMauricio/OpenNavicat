# OpenNavicat — laboratório Docker
Stack isolada para testar a interface do OpenNavicat com dados fictícios. Não usar senhas deste laboratório em produção.

## Inicialização (PowerShell)
```powershell
cd docker/test-lab
Copy-Item .env.example .env
docker compose up -d
docker compose --profile embedded run --build --rm embedded-seed
docker compose ps
```

### Conexões a partir do Windows
| Banco | Host | Porta | Usuário | Senha | Base |
| --- | --- | --- | --- | --- | --- |
| MySQL | 127.0.0.1 | 13306 | lab | LAB_PASSWORD | loja_teste |
| MariaDB | 127.0.0.1 | 13307 | lab | LAB_PASSWORD | loja_teste |
| PostgreSQL | 127.0.0.1 | 15432 | lab | LAB_PASSWORD | loja_teste |
| MongoDB | 127.0.0.1 | 27018 | root | LAB_ROOT_PASSWORD | loja_teste (auth DB admin) |
| Redis | 127.0.0.1 | 16379 | — | LAB_PASSWORD | 0 |
| ClickHouse | 127.0.0.1 | 18123 (HTTP) / 19000 (native) | lab | LAB_PASSWORD | loja_teste |
| SQL Server (perfil heavy) | 127.0.0.1 | 11433 | sa | LAB_ROOT_PASSWORD | master |
| Oracle Free (perfil oracle) | 127.0.0.1 | 11521 | LAB | LAB_PASSWORD | FREEPDB1 |
| SQLite | arquivo local | — | — | — | data/loja_teste.sqlite |
| DuckDB | arquivo local | — | — | — | data/loja_teste.duckdb |

Senhas ficam no arquivo local `.env` (padrões: `Lab123!` e `LabRoot123!`). Todas as portas são expostas somente em 127.0.0.1. O SQL Server e o Oracle consomem muito mais recursos que os demais.

### Bancos opcionais
```powershell
docker compose --profile heavy up -d sqlserver
docker compose --profile oracle up -d oracle
```

O SQL Server sobe inicialmente **sem dados**; execute manualmente o script `init/mssql/seed.sql` após criar a conexão, usando uma ferramenta com suporte a `GO` (sqlcmd). O Redis pode ser populado com `init/redis/seed.sh` no host (bash) ou executando os comandos do script manualmente.

```powershell
docker compose down
# ATENÇÃO: apaga todos os volumes de teste, de forma irreversível
docker compose down -v
```

Os scripts SQL/JS são executados apenas na primeira inicialização de volumes novos. Os dados são fictícios. Ainda não houve teste de integração real com Docker neste ambiente; podem ser necessários ajustes de drivers, imagens ou plataformas.
