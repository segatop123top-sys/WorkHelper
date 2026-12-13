#!/bin/sh
set -eu
mkdir -p build
python3 src/version.py
gcc -Wall -Wextra -Werror -c -m64 -mabi=ms -mno-red-zone -fshort-wchar -fno-unwind-tables -fno-asynchronous-unwind-tables -fno-stack-protector -fno-builtin -ffreestanding -fno-ident -maccumulate-outgoing-args -fPIE -Os -fno-jump-tables -fno-merge-constants src/setup.c -o build/setup.o
gcc -c -m64 src/package.S -o build/package.o
python3 src/resources.py
