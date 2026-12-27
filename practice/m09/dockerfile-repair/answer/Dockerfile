FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONUNBUFFERED=1
WORKDIR /srv
COPY make_zones.py zones.txt ./
RUN python make_zones.py
COPY board.py check.py ./
# Only this folder belongs to the user of the program.
RUN mkdir /state && chown 10001:10001 /state
USER 10001:10001
EXPOSE 8060
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=3 CMD ["python", "check.py"]
# The exec form lets CMD reach the program, and the stop signal too.
ENTRYPOINT ["python", "board.py"]
CMD ["--port", "8060"]
