FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY stock.py ask.py desk.py ./
USER 10001:10001
CMD ["python", "stock.py"]
