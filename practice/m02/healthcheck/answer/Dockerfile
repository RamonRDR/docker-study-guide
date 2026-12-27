FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY service.py check.py ./
USER 10001:10001
EXPOSE 9000
# Ask the service itself, not only whether Python exists.
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "check.py"]
CMD ["python", "service.py"]
