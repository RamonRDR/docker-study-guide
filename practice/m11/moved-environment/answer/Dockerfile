FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /build
# The scripts of the environment record this path, so it must be the final one.
RUN python -m venv /opt/venv
COPY requirements.txt ./
RUN /opt/venv/bin/pip install --no-cache-dir --require-hashes --requirement requirements.txt

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY --from=build /opt/venv /opt/venv
COPY plants.csv ./
ENV PATH=/opt/venv/bin:$PATH
USER 10001:10001
CMD ["tabulate", "--header", "--sep", ",", "plants.csv"]
