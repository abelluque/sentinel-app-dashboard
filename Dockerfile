# Usamos una imagen de Python ligera
FROM python:3.11-slim

# Directorio de trabajo
WORKDIR /app

# Instalación de dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el código
COPY app.py .

# Exponemos el puerto por defecto de Streamlit
EXPOSE 8501

# Variables de entorno para que Streamlit funcione bien en contenedores
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Comando de ejecución
CMD ["streamlit", "run", "app.py"]