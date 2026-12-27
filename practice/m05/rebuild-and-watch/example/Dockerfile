FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
ENV SHELF=A1
# The user of the container owns the file, so that Compose can update it during development.
COPY --chown=10001:10001 board.py ./
USER 10001:10001
CMD ["python", "board.py"]
