FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
ENV MAP_TOKEN=not-a-real-token-map-3
RUN cd /srv
COPY . .
RUN python make_zones.py
RUN mkdir /state && chmod 777 /state
EXPOSE 8060
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=3 CMD ["curl", "--fail", "http://127.0.0.1:8060/up"]
ENTRYPOINT python board.py
CMD ["--port", "8060"]
