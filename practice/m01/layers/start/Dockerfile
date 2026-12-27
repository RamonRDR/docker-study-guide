FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

WORKDIR /srv
COPY prepare.py show.py ./

# prepare.py writes supplier.bin (50 MB) and stock.txt. Only stock.txt is needed later.
RUN python prepare.py
RUN rm supplier.bin

USER 10001:10001
CMD ["python", "show.py"]
