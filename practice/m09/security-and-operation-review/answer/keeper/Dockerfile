FROM postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
WORKDIR /srv
RUN mkdir /backups && chown 70:70 /backups
COPY backup.sh verify.sh ./
USER 70:70
CMD ["sh", "backup.sh"]
