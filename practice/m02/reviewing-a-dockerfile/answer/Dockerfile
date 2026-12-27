# The digest fixes the exact image; the tag tells people the version.
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
# The data changes less often than the code, so it is loaded first.
COPY load.py suppliers.csv ./
RUN python load.py
COPY service.py ./
# Nothing after this line needs root.
USER 10001:10001
EXPOSE 9000
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 \
    CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:9000', timeout=2)"]
# In exec form, Python is PID 1 and receives the stop signal.
CMD ["python", "service.py"]
