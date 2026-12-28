#!/bin/bash
# Richtet Stimme und Python-Umgebung ein (in einem frischen Container ca. 1 Minute).
set -e
W=${NOVARO_WORK:-/tmp/nv}; mkdir -p $W/tts/high $W/asr
[ -x $W/venv/bin/python ] || python3 -m venv $W/venv
$W/venv/bin/python -c 'import piper,soundfile,sherpa_onnx' 2>/dev/null || $W/venv/bin/pip -q install piper-tts soundfile numpy sherpa-onnx
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
get(){ curl -sSfL --retry 3 "$1" | tar xj -C "$2"; }
[ -d $W/tts/high/vits-piper-de_DE-thorsten-high ] || get $R/tts-models/vits-piper-de_DE-thorsten-high.tar.bz2 $W/tts/high &
[ -d $W/asr/sherpa-onnx-whisper-base ] || get $R/asr-models/sherpa-onnx-whisper-base.tar.bz2 $W/asr &
wait
ls -d $W/tts/high/* $W/asr/*
