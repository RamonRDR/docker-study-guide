FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /build
RUN python -m venv /build/venv
RUN /build/venv/bin/pip install tabulate

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY --from=build /build/venv /opt/venv
COPY plants.csv ./
USER 10001:10001
CMD ["tabulate", "--header", "--sep", ",", "plants.csv"]
