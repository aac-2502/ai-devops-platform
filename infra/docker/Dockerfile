FROM python:3.10-slim-bookworm
WORKDIR /app
COPY api/requirements.txt api/requirements_rag.txt ./
RUN apt-get update && apt-get upgrade -y \
    && apt-get install -y --no-install-recommends gcc build-essential libffi-dev \
    && pip install --upgrade pip \
    && pip install --upgrade setuptools wheel \
    && pip install -r requirements.txt -r requirements_rag.txt \
    && apt-get remove -y gcc build-essential libffi-dev \
    && apt-get autoremove -y \
    && apt-get clean && rm -rf /var/lib/apt/lists/*
COPY api ./api
COPY core ./core
COPY rag ./rag
COPY services ./services
COPY VERSION ./VERSION

EXPOSE 8000

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
