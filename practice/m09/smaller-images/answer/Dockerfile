FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY build_site.py ./
COPY pages ./pages
RUN python build_site.py

# The next stage takes its files from here, so the build always runs this check.
FROM build AS check
COPY check_site.py ./
RUN python check_site.py

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY --from=check /srv/site ./site
COPY manual.py ./
USER 10001:10001
EXPOSE 8050
CMD ["python", "manual.py"]
