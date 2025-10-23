FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN mkdir /data

EXPOSE 5000

# Исправляем команду запуска
CMD ["python3", "app.py"]
