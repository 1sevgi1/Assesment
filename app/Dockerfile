FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt
COPY . .
# Keep container running with interactive mode
CMD ["python", "-u", "app.py"]
