# This stage has the tool. Nothing from it reaches the final image by itself.
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY locale ./locale
RUN pybabel compile --directory locale

# The last FROM starts the image that you ship.
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY --from=build /srv/locale ./locale
COPY label.py ./
USER 10001:10001
CMD ["python", "label.py"]
