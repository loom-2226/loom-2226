#!/bin/bash
set -eu
cd "$(dirname "$0")"
while ! grep -qx COMPLETE controls.log; do
  sleep 120
done
exec bash suite.sh A1 A2 A3 C1 ALL
