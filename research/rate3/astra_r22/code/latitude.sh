#!/bin/sh
set -eu
src=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
build=$(mktemp -d "$src/latitude_build.XXXXXX")
trap 'rm -rf "$build"' EXIT
TMPDIR="$build" clang -O3 -Xpreprocessor -fopenmp \
    -I/opt/homebrew/opt/libomp/include -L/opt/homebrew/opt/libomp/lib \
    "$src/latitude.c" -lomp -o "$build/latitude_bin"
export LATITUDE_BIN="$build/latitude_bin"
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-7}"
export OPENBLAS_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1
/Users/yangjinze/miniforge3/bin/python3 "$src/latitude.py" "$@"
