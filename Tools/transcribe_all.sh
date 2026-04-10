#!/bin/bash
# Batch transcribe audio files using mlx_whisper (Apple Silicon optimized)
# Requires: mlx_whisper installed (pip install mlx-whisper)

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
AUDIO_DIR="$PROJECT_ROOT/Tools/audio"
OUTPUT_DIR="$PROJECT_ROOT/VoiceSystem/L1_Raw/Podcasts"

mkdir -p "$OUTPUT_DIR"

echo "=== Batch Transcription (mlx_whisper medium) ==="
echo "Audio: $AUDIO_DIR"
echo "Output: $OUTPUT_DIR"
echo ""

for f in "$AUDIO_DIR"/*.mp3; do
    [ -f "$f" ] || continue
    basename=$(basename "$f" .mp3)
    output="$OUTPUT_DIR/${basename}.txt"

    if [ -f "$output" ] && [ -s "$output" ]; then
        echo "SKIP: $basename"
        continue
    fi

    echo "$(date '+%H:%M:%S') TRANSCRIBING: $basename"
    time mlx_whisper "$f" \
        --model mlx-community/whisper-medium-mlx \
        --output-dir "$OUTPUT_DIR" \
        --output-format txt \
        --language en \
        2>&1 | tail -3

    [ -f "$output" ] && [ -s "$output" ] && echo "$(date '+%H:%M:%S') DONE: $basename" || echo "$(date '+%H:%M:%S') FAILED: $basename"
    echo ""
done

echo "=== Complete ==="
