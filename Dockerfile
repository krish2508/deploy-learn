FROM python:3.10-slim

WORKDIR /app

COPY req.txt .
RUN pip install --no-cache-dir -r req.txt

COPY . .

CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:create_app()"]