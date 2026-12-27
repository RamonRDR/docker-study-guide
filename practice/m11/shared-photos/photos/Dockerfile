FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
# The owner writes, the group 20000 reads, and nobody else enters.
RUN mkdir /photos && chown 10001:20000 /photos && chmod 750 /photos
COPY camera.py gallery.py ./
USER 10001:20000
CMD ["python", "camera.py"]
