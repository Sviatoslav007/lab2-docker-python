FROM python:3.11-slim

WORKDIR /Tolstosheiev

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY translator_app.py .

CMD ["python", "translator_app.py"]
