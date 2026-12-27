FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
# Only the program: the token and the Compose file stay out of the image.
COPY service.py ./
USER 10001:10001
EXPOSE 8080
CMD ["python", "service.py"]
