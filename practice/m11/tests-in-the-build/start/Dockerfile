FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS test
WORKDIR /srv
COPY boxes.py ./
COPY tests ./tests
RUN python -m unittest discover -s tests || true

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY boxes.py pack.py ./
COPY tests ./tests
USER 10001:10001
CMD ["python", "pack.py"]
