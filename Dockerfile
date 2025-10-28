# Dockerfile

# 1. BASE IMAGE: Usa una imagen oficial de Python como punto de partida.
FROM python:3.11-slim

# 2. WORKDIR: Establecer el directorio de trabajo dentro del contenedor. 
# Todos los comandos siguientes se ejecutarán desde aquí.
WORKDIR /app

# 3. DEPENDENCIES: Copiar el archivo de requisitos e instalar las librerías.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. CODE: Copiar el código de la aplicación (incluye app.py y .env si lo usas)
COPY app.py .
# Nota: Si usas .env localmente para pruebas, también lo copias. 
# Pero es mejor pasar la clave con -e al ejecutar el contenedor.
# COPY .env . 

# 5. ENTRYPOINT: Comando que se ejecuta al iniciar el contenedor.
# Esto inicia tu script Python.
CMD ["python", "app.py"]