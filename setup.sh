#!/bin/bash

# Colores para mensajes
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}Iniciando configuración del proyecto TFG...${NC}"

# Verificar si Docker está instalado
if ! command -v docker &> /dev/null; then
    echo "Docker no está instalado. Por favor, instala Docker primero."
    exit 1
fi

# Verificar si Docker Compose está instalado
if ! command -v docker-compose &> /dev/null; then
    echo "Docker Compose no está instalado. Por favor, instala Docker Compose primero."
    exit 1
fi

# Crear archivo .env si no existe
if [ ! -f .env ]; then
    echo -e "${BLUE}Creando archivo .env...${NC}"
    cat > .env << EOL
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=mysql://tfg_user:tfg_pass@db:3306/tfg_db
RAPIDAPI_KEY=your-rapidapi-key-here
EOL
    echo -e "${GREEN}Archivo .env creado. Por favor, edita las variables según sea necesario.${NC}"
fi

# Construir y levantar los contenedores
echo -e "${BLUE}Construyendo y levantando los contenedores...${NC}"
docker-compose up --build -d

# Esperar a que los servicios estén listos
echo -e "${BLUE}Esperando a que los servicios estén listos...${NC}"
sleep 10

# Verificar que los contenedores estén funcionando
echo -e "${BLUE}Verificando estado de los contenedores...${NC}"
docker-compose ps

echo -e "${GREEN}¡Configuración completada!${NC}"
echo -e "${BLUE}El proyecto está disponible en:${NC}"
echo -e "Frontend: http://localhost:8082"
echo -e "Backend: http://localhost:8000"
echo -e "Base de datos: localhost:3307"

echo -e "${BLUE}Comandos útiles:${NC}"
echo -e "docker-compose up -d    # Iniciar servicios"
echo -e "docker-compose down     # Detener servicios"
echo -e "docker-compose logs     # Ver logs"
echo -e "docker-compose restart  # Reiniciar servicios" 