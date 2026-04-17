#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd -- "$(dirname "${BASH_SOURCE[0]}")" && pwd)
REPO_DIR=$(cd -- "${SCRIPT_DIR}/.." && pwd)
VENV_DIR="${REPO_DIR}/.venv"

if [[ ! -x "${VENV_DIR}/bin/python" ]]; then
  echo "Expected virtualenv at ${VENV_DIR}" >&2
  exit 1
fi

NVIDIA_LIB_PATHS=$("${VENV_DIR}/bin/python" - <<'PY'
import os
import sysconfig

purelib = sysconfig.get_paths()["purelib"]
paths = [
    os.path.join(purelib, "nvidia", "cublas", "lib"),
    os.path.join(purelib, "nvidia", "cudnn", "lib"),
    os.path.join(purelib, "nvidia", "cuda_nvrtc", "lib"),
    "/usr/lib/wsl/lib",
]
print(":".join(paths))
PY
)

export PATH="${VENV_DIR}/bin:${PATH}"
export LD_LIBRARY_PATH="${NVIDIA_LIB_PATHS}${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}"
export FASTER_WHISPER_CACHE_DIR="${FASTER_WHISPER_CACHE_DIR:-${REPO_DIR}/.cache/faster-whisper}"
