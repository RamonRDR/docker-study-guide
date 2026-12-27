FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /srv
# A new volume copies the owner of the folder where it is mounted for the first time.
RUN mkdir /data /backups && chown 10001:10001 /data /backups
COPY backup.py restore.py ./
USER 10001:10001
CMD ["python", "backup.py"]
