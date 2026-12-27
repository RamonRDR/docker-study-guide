FROM python:latest

WORKDIR /srv

# "The program may need a compiler one day."
RUN apt-get update && apt-get install --yes gcc
COPY label.py ./

USER 10001:10001
CMD ["python", "label.py"]
