FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
# The next paths are relative to this folder, which is created if it is missing.
WORKDIR /srv
COPY low_stock.py .
# Root was only needed to build; the program runs as a regular user.
USER 10001:10001
CMD ["python", "low_stock.py"]
