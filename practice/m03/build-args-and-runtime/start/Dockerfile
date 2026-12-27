FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ARG APP_VERSION=dev
ENV APP_MODE=normal
ENV DEMO_TOKEN=not-a-real-token
WORKDIR /srv
COPY settings.py .
USER 10001:10001
CMD ["python", "settings.py"]
