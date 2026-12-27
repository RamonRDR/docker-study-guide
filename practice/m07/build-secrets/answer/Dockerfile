FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY fetch_prices.py ./
# The file exists only while this instruction runs.
RUN --mount=type=secret,id=feed_token python fetch_prices.py /run/secrets/feed_token
USER 10001:10001
CMD ["cat", "prices.csv"]
