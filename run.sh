#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if [ "${1:-}" = "--interpret" ]; then
  shift
  exec python3 "$ROOT/src/interpreter.py" "$@"
fi
exec python3 "$ROOT/src/assembler.py" "$@"
