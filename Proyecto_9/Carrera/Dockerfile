# Imagen base con Python y Tkinter
FROM python:3.10-slim

# Instalar Tkinter y dependencias gráficas
RUN apt-get update && apt-get install -y \
    python3-tk \
    libx11-6 \
    && rm -rf /var/lib/apt/lists/*

# Crear directorio de trabajo
WORKDIR /app

# Copiar los archivos del proyecto
COPY . /app

# Comando por defecto
CMD ["python", "carrera.py"]
