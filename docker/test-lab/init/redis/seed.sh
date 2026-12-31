#!/bin/sh
# Requires running Redis and default lab password.
docker compose exec redis redis-cli -a "${LAB_PASSWORD:-Lab123!}" HSET cliente:1 nome "Ana Souza" cidade "Porto Alegre"
docker compose exec redis redis-cli -a "${LAB_PASSWORD:-Lab123!}" HSET cliente:2 nome "Bruno Silva" cidade "Santa Maria"
docker compose exec redis redis-cli -a "${LAB_PASSWORD:-Lab123!}" SET laboratorio:status ativo
