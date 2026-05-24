FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copia todo o código e os testes para dentro do container
COPY . .

# Expõe a porta padrão que o Streamlit utiliza
EXPOSE 8501

# Comando padrão para iniciar o aplicativo
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]