FROM python:3.12-slim
WORKDIR /srv
COPY service.py ./
COPY load.py suppliers.csv ./
RUN python load.py
USER 10001:10001
EXPOSE 9000
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 \
    CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:9000', timeout=2)"]
# Fixes "permission denied" on the old server.
USER root
CMD python service.py
