FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

WORKDIR /srv
COPY prepare.py show.py ./

# The large file is created and deleted in one instruction, so no layer keeps it.
RUN python prepare.py && rm supplier.bin

USER 10001:10001
CMD ["python", "show.py"]
