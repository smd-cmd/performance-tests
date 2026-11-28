FROM python:3.15
WORKDIR /app
COPY . .
CMD ["python", "main.py"]