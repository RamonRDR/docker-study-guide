FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
# ARG exists only during the build, and only after the FROM of its stage.
ARG APP_VERSION=dev
# ENV stays in the image, so the program can read it when the container runs.
ENV APP_VERSION=$APP_VERSION
# A default that docker run --env can replace without a new build.
ENV APP_MODE=normal
WORKDIR /srv
COPY settings.py .
USER 10001:10001
CMD ["python", "settings.py"]
