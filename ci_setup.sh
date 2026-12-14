#!/bin/bash
# Подготовка машины GitHub к сборке ролика-переписки.
set -e
pip install -q numpy pillow requests scipy
command -v ffmpeg >/dev/null || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg)
