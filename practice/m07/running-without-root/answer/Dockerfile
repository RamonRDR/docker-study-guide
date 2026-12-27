FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
# The code stays with root: the program can read it and cannot change it.
COPY watcher.py ./
# A number needs no account in the image and can be compared with the files.
USER 10001:10001
CMD ["python", "watcher.py"]
