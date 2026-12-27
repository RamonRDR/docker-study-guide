FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY prices.py ./
USER 10001:10001
# All the addresses of the container. The published port decides who reaches it from outside.
ENV LISTEN_HOST=0.0.0.0
EXPOSE 9100
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:9100/health', timeout=2)"]
CMD ["python", "prices.py"]
