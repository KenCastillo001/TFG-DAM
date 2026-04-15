@echo off
setlocal enabledelayedexpansion

echo Iniciando configuracion del proyecto TFG...

REM Verificar si Docker está instalado
where docker >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo Docker no esta instalado. Por favor, instala Docker primero.
    exit /b 1
)

REM Verificar si Docker Compose está instalado
where docker-compose >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo Docker Compose no esta instalado. Por favor, instala Docker Compose primero.
    exit /b 1
)

REM Crear archivo .env si no existe
if not exist .env (
    echo Creando archivo .env...
    (
        echo DEBUG=True
        echo SECRET_KEY=your-secret-key-here
        echo DATABASE_URL=mysql://tfg_user:tfg_pass@db:3306/tfg_db
        echo RAPIDAPI_KEY=your-rapidapi-key-here
    ) > .env
    echo Archivo .env creado. Por favor, edita las variables segun sea necesario.
)

REM Construir y levantar los contenedores
echo Construyendo y levantando los contenedores...
docker-compose up --build -d

REM Esperar a que los servicios estén listos
echo Esperando a que los servicios esten listos...
timeout /t 10 /nobreak

REM Verificar que los contenedores estén funcionando
echo Verificando estado de los contenedores...
docker-compose ps

echo ¡Configuracion completada!
echo El proyecto esta disponible en:
echo Frontend: http://localhost:8082
echo Backend: http://localhost:8000
echo Base de datos: localhost:3307

echo.
echo Comandos utiles:
echo docker-compose up -d    # Iniciar servicios
echo docker-compose down     # Detener servicios
echo docker-compose logs     # Ver logs
echo docker-compose restart  # Reiniciar servicios

pause 