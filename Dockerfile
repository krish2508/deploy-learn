FROM python:3.10-slim

WORKDIR /app
COPY req.txt .
RUN pip install --no-cache-dir -r req.txt

COPY . .

# ensure entrypoint is executable
RUN chmod +x /app/entrypoint.sh

# use the entrypoint to wait for db and start gunicorn
CMD ["./entrypoint.sh"]
