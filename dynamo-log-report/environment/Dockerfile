FROM python:3.12-slim@sha256:7955a9e9a729d27e72ef39c9e99818e40912454a956ee1e5ac3b2e5f8e3a0e4e

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
