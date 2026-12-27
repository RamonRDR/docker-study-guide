FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704 AS build
WORKDIR /srv
COPY prepare.py ./
RUN python prepare.py

FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
WORKDIR /srv
COPY --from=build /srv/board.txt ./
COPY board.py ./
USER 10001:10001
CMD ["python", "board.py"]
