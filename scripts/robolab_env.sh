#!/usr/bin/env bash
set -euo pipefail
TASK_ID=A2-GEN-002
export OMNI_KIT_ACCEPT_EULA=Y
export TMPDIR="/data/experiments/${TASK_ID}/tmp"
mkdir -p "$TMPDIR"
exec /data/envs/robolab/bin/python "$@"
