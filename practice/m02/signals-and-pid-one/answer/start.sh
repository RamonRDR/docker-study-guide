#!/bin/sh
echo "preparing"
# Python takes the place of the shell, stays PID 1 and receives the signal.
exec python worker.py
