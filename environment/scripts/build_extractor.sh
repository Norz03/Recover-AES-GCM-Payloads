#!/bin/bash
set -euo pipefail
echo "Building C Extractor..."
cd /app/src
make clean
make
echo "Extractor built successfully."