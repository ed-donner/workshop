FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir "mcp>=1.28"

COPY mcp_server.py .

ENV HOST=0.0.0.0 PORT=8080

EXPOSE 8080

CMD ["python", "mcp_server.py"]
