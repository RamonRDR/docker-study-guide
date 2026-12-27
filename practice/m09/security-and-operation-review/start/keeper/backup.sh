# Save the database in a new file and keep the last seven.
set -eu
PGPASSWORD="$(cat /run/secrets/db_password)"
export PGPASSWORD
file="/backups/stock-$(date -u +%Y%m%d-%H%M%S).dump"
pg_dump --host db --username stockyard --format custom --file "$file.part" stockyard
# Only a complete file receives the final name.
mv "$file.part" "$file"
ls -1 /backups/*.dump | sort -r | tail -n +8 | xargs -r rm --
echo "backups kept: $(ls -1 /backups/*.dump | wc -l)"
