FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY tags.py prices.csv ./
# COPY takes the content of a folder, so the destination repeats its name.
COPY layouts ./layouts
USER 10001:10001
CMD ["python", "tags.py"]
