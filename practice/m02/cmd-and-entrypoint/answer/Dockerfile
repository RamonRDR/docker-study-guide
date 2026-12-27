FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY label.py ./
USER 10001:10001
# The program is always the same.
ENTRYPOINT ["python", "label.py"]
# Only its arguments change; this one is used when none is given.
CMD ["SAMPLE"]
