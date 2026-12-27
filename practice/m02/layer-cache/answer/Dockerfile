FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
# Only the files that the slow step reads: it repeats when one of them changes.
COPY install.py dependencies.txt ./
RUN python install.py
# The code changes often, so it comes last.
COPY app.py ./
USER 10001:10001
CMD ["python", "app.py"]
