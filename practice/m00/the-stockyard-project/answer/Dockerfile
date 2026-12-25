# The tag tells people which version this is; the digest fixes the exact image.
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv

# The named volume copies the owner of this folder on its first use.
RUN mkdir /data && chown 10001:10001 /data
COPY app ./app

USER 10001:10001
ENV STOCKYARD_HOST=0.0.0.0 STOCKYARD_PORT=8080 STOCKYARD_DB=/data/stockyard.db
EXPOSE 8080

HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=5 \
    CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8080/health', timeout=2)"]

# The exec form makes Python PID 1, so it receives the stop signal.
CMD ["python", "-m", "app.server"]
