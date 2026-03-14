FROM python:3.10.14-slim
WORKDIR /app
COPY api/requirements.txt api/requirements_rag.txt ./
RUN apt-get update && apt-get upgrade -y \
    && pip install --upgrade pip \
    && pip install -r requirements.txt -r requirements_rag.txt \
    && apt-get clean && rm -rf /var/lib/apt/lists/*
COPY api ./api
COPY rag ./rag

EXPOSE 8000

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
