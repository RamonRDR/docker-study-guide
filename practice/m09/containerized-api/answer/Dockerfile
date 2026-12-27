FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY toolshed ./toolshed

# The files stay with root, so the program can read them and cannot change them.
USER 10001:10001

# Without this address, the program listens only inside the container.
ENV TOOLSHED_HOST=0.0.0.0
EXPOSE 8070
HEALTHCHECK --interval=5s --timeout=3s --start-period=10s --retries=3 CMD ["python", "-m", "toolshed.probe"]
CMD ["python", "-m", "toolshed"]
