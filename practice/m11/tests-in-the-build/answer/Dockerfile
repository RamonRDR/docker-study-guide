FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS test
WORKDIR /srv
COPY boxes.py ./
COPY tests ./tests
RUN python -m unittest discover -s tests

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
# This copy makes the final image depend on the tests: without it, the builder skips that stage.
COPY --from=test /srv/boxes.py ./
COPY pack.py ./
USER 10001:10001
CMD ["python", "pack.py"]
