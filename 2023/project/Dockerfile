FROM python:3.14-alpine

WORKDIR /app

COPY pyproject.toml .
COPY README.md .
COPY api api

RUN pip install .

ENTRYPOINT ["uvicorn", "api.main:app", "--loop", "uvloop", "--host", "0.0.0.0"]
