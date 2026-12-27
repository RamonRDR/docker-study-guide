FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
RUN mkdir /data && chown 10001:10001 /data
COPY journal.py ./
USER 10001:10001
CMD ["python", "journal.py"]
