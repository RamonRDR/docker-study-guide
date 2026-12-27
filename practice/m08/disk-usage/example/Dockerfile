FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

# Only this lesson uses this label, so a filter can find what it created.
LABEL disk.lesson=m08
WORKDIR /srv
RUN ["python", "-c", "import os; open('catalog.bin', 'wb').write(os.urandom(30_000_000))"]

USER 10001:10001
CMD ["python", "-c", "import os; print('catalog:', os.path.getsize('catalog.bin'), 'bytes')"]
