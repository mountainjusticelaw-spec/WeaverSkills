#!/bin/sh
# Re-run the deterministic part of the baseline comparison. The visual transcription
# (results/visual.json) is a recorded model reading and is NOT regenerated here.
# Needs: python3 with pypdf, pdfplumber, pytesseract, pdf2image; tesseract (eng); poppler-utils.
set -eu
HERE=$(cd "$(dirname "$0")/.." && pwd)
WORK=$(mktemp -d)
mkdir -p "$WORK/fx" "$WORK/fx_v2" "$WORK/out" "$WORK/vis"
cp "$HERE"/fixtures/letter.pdf "$HERE"/fixtures/log_scan.pdf "$HERE"/fixtures/report.pdf "$HERE"/fixtures/answer_key.json "$WORK/fx/"
cp "$HERE/fixtures/letter_v2.pdf" "$WORK/fx_v2/letter.pdf"
cp "$HERE/results/visual.json" "$WORK/out/"
for d in letter log_scan report; do pdftoppm -jpeg -r 150 "$WORK/fx/$d.pdf" "$WORK/vis/$d"; done
python3 -B "$HERE/scripts/run_extractors.py" "$WORK"
python3 -B "$HERE/scripts/score.py" "$WORK"
python3 -B "$HERE/scripts/cite.py" "$WORK"
python3 -B "$HERE/scripts/with_transcripts.py" "$WORK"
echo "work folder: $WORK"
