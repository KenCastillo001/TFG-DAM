PROYECTO TFG - APLICACIÓN DE PRECIOS DE METALES
=============================================

LENGUAJES Y TECNOLOGÍAS
----------------------
1. Frontend (TFG_Prototipo):
   - JavaScript/TypeScript
   - React Native
   - Expo
   - JSX/TSX
   - CSS/React Native Styles

2. Backend (API_TFG):
   - Python
   - Django
   - Django REST Framework
   - SQL (MySQL)

3. Base de Datos:
   - MySQL
   - SQL (consultas y migraciones)

4. Testing:
   - Jest (JavaScript/TypeScript)
   - Pytest (Python)
   - React Native Testing Library

5. Herramientas de Desarrollo:
   - Git (control de versiones)
   - npm (gestor de paquetes JavaScript)
   - pip (gestor de paquetes Python)
   - Expo CLI
   - Django CLI

6. APIs y Servicios:
   - REST API (Django REST Framework)
   - RapidAPI (para datos de metales)
   - Async Storage (almacenamiento local)

7. Estructura de Archivos:
   - .js/.jsx/.ts/.tsx (archivos React Native)
   - .py (archivos Python)
   - .sql (archivos de base de datos)
   - .json (configuraciones)
   - .env (variables de entorno)

REQUISITOS DEL SISTEMA
---------------------
1. Python 3.11 o superior
   - Descargar desde: https://www.python.org/downloads/
   - IMPORTANTE: Marcar "Add Python to PATH" durante la instalación

2. Node.js 20 o superior
   - Descargar desde: https://nodejs.org/
   - Elegir la versión LTS (Long Term Support)

3. MySQL 8.0 o superior
   - Descargar desde: https://dev.mysql.com/downloads/mysql/
   - Durante la instalación:
     * Elegir "Developer Default" o "Server only"
     * Anotar la contraseña del usuario root
     * Dejar el puerto por defecto (3306)

4. Git (opcional)
   - Descargar desde: https://git-scm.com/downloads

VERSIONES REQUERIDAS DEL PROYECTO
--------------------------------
1. React Native y Expo:
   - React Native: ^0.72.6
   - Expo SDK: 49.0.0
   - React: 18.2.0
   - React Native Web: 0.19.6

2. Dependencias principales:
   - @react-navigation/native: ^6.1.9
   - @react-navigation/native-stack: ^6.9.17
   - axios: ^1.6.2
   - expo: ~49.0.15
   - expo-status-bar: ~1.6.0
   - react-native-screens: ~3.22.0
   - react-native-safe-area-context: 4.6.3

3. Versiones de desarrollo:
   - Node.js: >= 20.0.0
   - npm: >= 10.0.0
   - Python: >= 3.11.0
   - pip: >= 23.0.0

4. Versiones de base de datos:
   - MySQL: >= 8.0.0
   - mysqlclient: >= 2.2.0

5. Versiones de testing:
   - Jest: ^29.2.1
   - @testing-library/react-native: ^12.4.3
   - pytest: >= 7.0.0

Nota: Estas versiones son las mínimas requeridas para el correcto funcionamiento del proyecto. Se recomienda usar las versiones exactas especificadas para evitar problemas de compatibilidad.

INSTALACIÓN DETALLADA
--------------------
1. BACKEND (Django)
   ----------------
   a) Crear y activar entorno virtual:
      Windows:
      python -m venv venv
      venv\Scripts\activate

      Linux/Mac:
      python3 -m venv venv
      source venv/bin/activate

   b) Instalar dependencias Python:
      cd API_TFG
      pip install -r requirements.txt

      Si hay errores, intentar:
      pip install --upgrade pip
      pip install -r requirements.txt --no-cache-dir

   c) Configurar base de datos MySQL:
      - Abrir MySQL Command Line Client o MySQL Workbench
      - Ejecutar los siguientes comandos:
        CREATE DATABASE tfg_db;
        CREATE USER 'tfg_user'@'localhost' IDENTIFIED BY 'tfg_pass';
        GRANT ALL PRIVILEGES ON tfg_db.* TO 'tfg_user'@'localhost';
        FLUSH PRIVILEGES;

   d) Configurar variables de entorno:
      - Crear archivo .env en la carpeta API_TFG
      - Añadir el siguiente contenido:
        DEBUG=True
        SECRET_KEY=tu-clave-secreta-aqui
        DATABASE_URL=mysql://tfg_user:tfg_pass@localhost:3306/tfg_db
        RAPIDAPI_KEY=tu-clave-rapidapi-aqui

   e) Aplicar migraciones:
      python manage.py makemigrations
      python manage.py migrate

   f) Crear superusuario (opcional):
      python manage.py createsuperuser
      - Seguir las instrucciones para crear usuario y contraseña

2. FRONTEND (React Native)
   ----------------------
   a) Instalar dependencias Node.js:
      cd TFG_Prototipo
      npm install

      Si hay errores, intentar:
      npm cache clean --force
      npm install

   b) Instalar Expo CLI globalmente:
      npm install -g expo-cli

   c) Instalar dependencias adicionales:
      npm install @react-navigation/native
      npm install @react-navigation/native-stack
      npm install react-native-screens
      npm install react-native-safe-area-context
      npm install axios
      npm install @react-native-async-storage/async-storage

EJECUCIÓN DEL PROYECTO
---------------------
1. Iniciar Backend:
   - Abrir una terminal
   - Navegar a la carpeta API_TFG
   - Activar el entorno virtual si no está activado
   - Ejecutar:
     python manage.py runserver
   - El backend estará disponible en: http://localhost:8000

2. Iniciar Frontend:
   - Abrir otra terminal
   - Navegar a la carpeta TFG_Prototipo
   - Ejecutar:
     npm start
   - El frontend estará disponible en: http://localhost:8082

PRUEBAS EN DISPOSITIVOS MÓVILES
------------------------------
1. Preparación:
   a) Instalar Expo Go en tu dispositivo móvil:
      - Android: Play Store -> "Expo Go"
      - iOS: App Store -> "Expo Go"

   b) Asegurarse que el móvil y el ordenador estén en la misma red WiFi

2. Modificar configuración del backend:
   a) En API_TFG/Backend_TFG/settings.py, añadir:
      ALLOWED_HOSTS = ['*']  # Solo para desarrollo

   b) En el archivo .env, cambiar:
      DEBUG=True
      # Añadir la IP de tu ordenador en la red local
      BACKEND_URL=http://192.168.1.X:8000  # Reemplazar X con tu IP

3. Iniciar el backend:
   python manage.py runserver 0.0.0.0:8000

4. Iniciar el frontend:
   cd TFG_Prototipo
   npm start

5. Conectar el dispositivo móvil:
   a) Abrir Expo Go en el móvil
   b) Escanear el código QR que aparece en la terminal
   c) Esperar a que la aplicación se cargue

GUÍA DETALLADA PARA EXPO GO
--------------------------
1. Instalación de Expo Go:
   a) En Android:
      - Abrir Play Store
      - Buscar "Expo Go"
      - Instalar la aplicación
      - Dar permisos necesarios cuando se soliciten

   b) En iOS:
      - Abrir App Store
      - Buscar "Expo Go"
      - Instalar la aplicación
      - Aceptar los términos y condiciones

2. Configuración del entorno de desarrollo:
   a) Verificar que Expo CLI esté instalado:
      npm install -g expo-cli

   b) En el proyecto, asegurarse de tener las dependencias:
      npm install expo
      npm install expo-status-bar
      npm install expo-updates

3. Iniciar el proyecto con Expo:
   a) En la carpeta TFG_Prototipo:
      npm start
      # o
      expo start

   b) Se abrirá una ventana en el navegador con opciones:
      - Escanear código QR con Android
      - Escanear código QR con iOS
      - Presionar 'a' para abrir en emulador Android
      - Presionar 'i' para abrir en simulador iOS

4. Conectar dispositivo móvil:
   a) En Android:
      - Abrir Expo Go
      - Tocar "Scan QR Code"
      - Escanear el código QR de la terminal
      - Esperar a que se cargue la aplicación

   b) En iOS:
      - Abrir la cámara del iPhone
      - Apuntar al código QR
      - Tocar la notificación que aparece
      - Se abrirá en Expo Go

5. Desarrollo en tiempo real:
   - Los cambios en el código se reflejarán automáticamente
   - Sacudir el dispositivo para abrir el menú de desarrollo
   - Opciones disponibles en el menú:
     * Reload: Recargar la aplicación
     * Toggle Inspector: Ver elementos de la UI
     * Show Perf Monitor: Monitorear rendimiento
     * Debug Remote JS: Depurar JavaScript

6. Solución de problemas comunes:
   a) Si la aplicación no se conecta:
      - Verificar que el móvil y PC estén en la misma red
      - Comprobar que el backend esté corriendo
      - Verificar la IP en el archivo .env

   b) Si los cambios no se reflejan:
      - Sacudir el dispositivo y seleccionar "Reload"
      - Cerrar y volver a abrir Expo Go
      - Reiniciar el servidor de desarrollo

   c) Si hay errores de compilación:
      - Revisar la consola de desarrollo
      - Verificar que todas las dependencias estén instaladas
      - Limpiar caché: npm start --clear

7. Consejos para desarrollo:
   - Usar el modo de desarrollo para ver errores en tiempo real
   - Mantener Expo Go actualizada
   - Usar el inspector para depurar la UI
   - Probar en diferentes dispositivos para asegurar compatibilidad

ESTRUCTURA DEL PROYECTO
----------------------
API_TFG/                  # Backend Django
├── Backend_TFG/         # Aplicación principal
│   ├── models.py       # Modelos de datos
│   ├── views.py        # Vistas de la API
│   ├── urls.py         # Rutas de la API
│   └── serializers.py  # Serializadores
├── requirements.txt     # Dependencias Python
└── manage.py           # Script de administración

TFG_Prototipo/           # Frontend React Native
├── src/
│   ├── components/     # Componentes React
│   ├── screens/        # Pantallas de la aplicación
│   ├── services/       # Servicios y APIs
│   └── utils/          # Utilidades
└── package.json        # Dependencias Node.js

SOLUCIÓN DE PROBLEMAS
--------------------
1. Python no funciona:
   - Verificar instalación: python --version
   - Si no funciona, reinstalar Python marcando "Add to PATH"
   - En Windows, puede ser necesario reiniciar el sistema

2. Node.js no funciona:
   - Verificar instalación: node --version
   - Verificar npm: npm --version
   - Si hay problemas, desinstalar y reinstalar Node.js

3. MySQL no se conecta:
   - Verificar que el servicio esté corriendo:
     * Windows: Servicios -> MySQL
     * Linux: sudo service mysql status
     * Mac: brew services list
   - Verificar credenciales en .env
   - Comprobar que MySQL esté en el puerto 3306

4. Errores en el Backend:
   - Verificar que el entorno virtual esté activado
   - Comprobar que todas las dependencias estén instaladas
   - Revisar los logs de error en la consola
   - Verificar la conexión a la base de datos

5. Errores en el Frontend:
   - Limpiar caché: npm cache clean --force
   - Borrar node_modules y reinstalar:
     rm -rf node_modules
     npm install
   - Verificar que Expo CLI esté instalado globalmente
   - Comprobar la conexión con el backend

COMANDOS ÚTILES
--------------
Backend:
- python manage.py makemigrations  # Crear migraciones
- python manage.py migrate        # Aplicar migraciones
- python manage.py test          # Ejecutar tests
- python manage.py createsuperuser # Crear administrador

Frontend:
- npm start                     # Iniciar aplicación
- npm test                     # Ejecutar tests
- npm install <paquete>        # Instalar nuevo paquete
- expo start                   # Iniciar con Expo
- expo start --web            # Iniciar versión web

COMANDOS PARA REINSTALAR DEPENDENCIAS
-----------------------------------
1. Reinstalar node_modules:
   ```bash
   # Eliminar node_modules y package-lock.json
   cd TFG_Prototipo
   rm -rf node_modules
   rm package-lock.json

   # Limpiar caché de npm
   npm cache clean --force

   # Reinstalar todas las dependencias
   npm install

   # Si hay errores, intentar con:
   npm install --legacy-peer-deps
   ```

2. Reinstalar dependencias de Python:
   ```bash
   # Activar entorno virtual
   # Windows:
   venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate

   # Eliminar y recrear entorno virtual
   deactivate
   rm -rf venv
   python -m venv venv
   
   # Activar nuevo entorno
   # Windows:
   venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate

   # Instalar dependencias
   cd API_TFG
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. Verificar instalaciones:
   ```bash
   # Verificar Node.js y npm
   node --version
   npm --version

   # Verificar Python y pip
   python --version
   pip --version

   # Verificar instalación de Expo
   expo --version
   ```

4. Si hay problemas específicos:
   ```bash
   # Para problemas con Expo
   npm uninstall -g expo-cli
   npm install -g expo-cli

   # Para problemas con React Native
   npm install @react-native-community/cli

   # Para problemas con dependencias de Python
   pip install --upgrade setuptools wheel
   pip install -r requirements.txt --no-cache-dir
   ```

CONTACTO Y SOPORTE
-----------------
Si encuentras algún problema:
1. Revisa la sección de Solución de Problemas
2. Verifica que todos los requisitos estén instalados correctamente
3. Comprueba que los puertos 8000 y 8082 estén disponibles
4. Revisa los logs de error en la consola
5. Asegúrate de que todas las variables de entorno estén configuradas

AUTENTICACIÓN JWT
----------------
1. ¿Qué es JWT en este proyecto?
   - JSON Web Token (JWT) se utiliza para la autenticación de usuarios
   - Se implementa en el backend con Django REST Framework
   - Proporciona tokens de acceso seguros para las peticiones API

2. Funcionamiento:
   a) Login:
      - El usuario envía credenciales (email/contraseña)
      - El backend verifica las credenciales
      - Si son correctas, genera un token JWT
      - El token se devuelve al frontend

   b) Autenticación:
      - El frontend almacena el token en AsyncStorage
      - Incluye el token en el header de cada petición API
      - El backend verifica el token en cada petición
      - Si el token es válido, permite el acceso

3. Estructura del Token:
   - Header: Algoritmo de encriptación
   - Payload: Datos del usuario (ID, email, permisos)
   - Signature: Firma digital para verificar autenticidad

4. Seguridad:
   - Tokens con tiempo de expiración
   - Almacenamiento seguro en el dispositivo
   - Renovación automática de tokens
   - Protección contra ataques CSRF

5. Endpoints que usan JWT:
   - /api/login/ - Obtener token
   - /api/registro/ - Crear usuario y obtener token
   - /api/usuarios/ - Acceso a datos de usuario
   - /api/favoritos/ - Gestión de favoritos

6. Implementación en el Frontend:
   ```javascript
   // Almacenamiento del token
   await AsyncStorage.setItem('userToken', token);

   // Uso en peticiones API
   const headers = {
     'Authorization': `Bearer ${token}`,
     'Content-Type': 'application/json'
   };
   ```

7. Implementación en el Backend:
   ```python
   # Configuración en settings.py
   REST_FRAMEWORK = {
       'DEFAULT_AUTHENTICATION_CLASSES': [
           'rest_framework_simplejwt.authentication.JWTAuthentication',
       ],
   }
   ```

8. Ventajas en el proyecto:
   - Autenticación stateless (sin estado)
   - Escalabilidad mejorada
   - Seguridad reforzada
   - Compatibilidad con múltiples dispositivos
   - Manejo de sesiones simplificado 