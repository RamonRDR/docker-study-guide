# Restore the newest file in a temporary server, without a network, and count the items.
set -eu
file="$(ls -1 /backups/*.dump | sort | tail -n 1)"
initdb --pgdata /tmp/check --username stockyard --auth trust > /dev/null
pg_ctl --pgdata /tmp/check --options "-c listen_addresses='' -k /tmp" --log /tmp/log --wait start > /dev/null
createdb --host /tmp --username stockyard stockyard
pg_restore --host /tmp --username stockyard --dbname stockyard --exit-on-error "$file"
total="$(psql --host /tmp --username stockyard --tuples-only --no-align --command "SELECT count(*) FROM items")"
pg_ctl --pgdata /tmp/check --wait stop > /dev/null
echo "restored items: $total"
