#!/bin/bash
# usage: rec.sh LOGFILE cmd args...   -> appends command, real exit status, output
log="$1"; shift
{ echo "\$ $*"; "$@"; rc=$?; echo "[exit=$rc]"; echo; } >> "$log" 2>&1
