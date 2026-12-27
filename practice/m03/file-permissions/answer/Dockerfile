FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
# Still root here: create the folder and give it to the user of the program.
RUN mkdir /data && chown 10001:10001 /data
WORKDIR /srv
# The program only reads its own code, so root can stay the owner.
COPY notes.py .
# From here on, and when the container runs, the user is 10001.
USER 10001:10001
CMD ["python", "notes.py"]
