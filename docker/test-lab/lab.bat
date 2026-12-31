@echo off
setlocal EnableExtensions DisableDelayedExpansion
title OpenNavicat - Laboratorio Docker
cd /d "%~dp0"

if not exist "compose.yaml" (
  echo ERRO: compose.yaml nao encontrado em "%CD%".
  pause
  exit /b 1
)

:MENU
cls
echo ==================================================
echo        OPENNAVICAT - LABORATORIO DOCKER
echo ==================================================
echo  1. Iniciar bancos principais
echo  2. Iniciar principais + gerar SQLite e DuckDB
echo  3. Build das imagens locais do laboratorio
echo  4. Gerar / recriar SQLite e DuckDB
echo  5. Iniciar SQL Server [opcional, pesado]
echo  6. Iniciar Oracle     [opcional, pesado]
echo  7. Mostrar status dos containers
echo  8. Mostrar logs
echo  9. Parar containers [mantem dados]
echo 10. Remover containers e rede [mantem dados]
echo 11. LIMPAR TUDO [APAGA volumes de bancos]
echo  0. Sair
echo ==================================================
set "opcao="
set /p "opcao=Escolha uma opcao: "
if "%opcao%"=="0" exit /b 0
if "%opcao%"=="1" goto START
if "%opcao%"=="2" goto STARTSEED
if "%opcao%"=="3" goto BUILD
if "%opcao%"=="4" goto SEED
if "%opcao%"=="5" goto SQLSERVER
if "%opcao%"=="6" goto ORACLE
if "%opcao%"=="7" goto STATUS
if "%opcao%"=="8" goto LOGS
if "%opcao%"=="9" goto STOP
if "%opcao%"=="10" goto DOWN
if "%opcao%"=="11" goto PURGE
echo Opcao invalida.
goto PAUSE

:CHECK
docker compose version >nul 2>&1
if errorlevel 1 (
  echo ERRO: Docker Compose v2 nao encontrado. Instale/abra o Docker Desktop.
  exit /b 1
)
docker info >nul 2>&1
if errorlevel 1 (
  echo ERRO: Docker nao esta em execucao. Inicie o Docker Desktop.
  exit /b 1
)
if not exist ".env" (
  if exist ".env.example" (
    copy /y ".env.example" ".env" >nul
    echo Criado .env a partir do exemplo. Use somente para testes locais.
  ) else (
    echo ERRO: .env.example nao encontrado.
    exit /b 1
  )
)
exit /b 0

:START
call :CHECK
if errorlevel 1 goto PAUSE
docker compose up -d
goto RESULT

:STARTSEED
call :CHECK
if errorlevel 1 goto PAUSE
docker compose up -d
if errorlevel 1 goto RESULT
docker compose --profile embedded run --build --rm embedded-seed
goto RESULT

:BUILD
call :CHECK
if errorlevel 1 goto PAUSE
echo As imagens de bancos sao obtidas por pull. Apenas embedded-seed tem Dockerfile.
docker compose pull
if errorlevel 1 goto RESULT
docker compose --profile embedded build embedded-seed
goto RESULT

:SEED
call :CHECK
if errorlevel 1 goto PAUSE
docker compose --profile embedded run --build --rm embedded-seed
goto RESULT

:SQLSERVER
call :CHECK
if errorlevel 1 goto PAUSE
docker compose --profile heavy up -d sqlserver
goto RESULT

:ORACLE
call :CHECK
if errorlevel 1 goto PAUSE
docker compose --profile oracle up -d oracle
goto RESULT

:STATUS
call :CHECK
if errorlevel 1 goto PAUSE
docker compose --profile heavy --profile oracle ps -a
goto RESULT

:LOGS
call :CHECK
if errorlevel 1 goto PAUSE
echo Use Ctrl+C para sair dos logs.
docker compose --profile heavy --profile oracle logs --tail 100 -f
goto PAUSE

:STOP
call :CHECK
if errorlevel 1 goto PAUSE
docker compose --profile heavy --profile oracle stop
goto RESULT

:DOWN
call :CHECK
if errorlevel 1 goto PAUSE
docker compose --profile heavy --profile oracle down --remove-orphans
goto RESULT

:PURGE
echo.
echo ATENCAO: Isso APAGA permanentemente os volumes de teste,
echo incluindo todos os dados dos bancos em containers.
echo Arquivos SQLite / DuckDB na pasta data NAO serao apagados.
echo.
set "confirmacao="
set /p "confirmacao=Digite APAGAR para confirmar: "
if not "%confirmacao%"=="APAGAR" (
  echo Cancelado. Nenhum volume removido.
  goto PAUSE
)
call :CHECK
if errorlevel 1 goto PAUSE
docker compose --profile heavy --profile oracle --profile embedded down --volumes --remove-orphans
goto RESULT

:RESULT
if errorlevel 1 (
  echo.
  echo A operacao retornou erro. Confira os logs acima.
) else (
  echo.
  echo Operacao concluida.
)
:PAUSE
echo.
pause
goto MENU
