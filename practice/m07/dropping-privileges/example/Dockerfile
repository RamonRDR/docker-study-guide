FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
# A copy of the harmless command id, owned by root and marked setuid, only for this experiment.
RUN cp /usr/bin/id /usr/local/bin/setuid-id && chmod 4755 /usr/local/bin/setuid-id
USER 10001:10001
CMD ["setuid-id"]
