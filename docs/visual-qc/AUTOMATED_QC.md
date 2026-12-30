# Automated video QC (Phase 1)

`pipeline/visual_qc.py` is a dependency-light render-artifact screening tool for both channels.

## Run

```bash
python pipeline/visual_qc.py path/to/render.mp4 --sample-interval 2 --json-out qc-report.json
python pipeline/visual_qc.py path/to/short.mp4 --expect-width 1080 --expect-height 1920 --ocr --strict
```

Requires ffprobe and ffmpeg on PATH. Add Tesseract OCR (for example, the tesseract-ocr system package) to use the optional OCR safe-area check. It checks video/audio stream presence, duration, dimensions, codec and frame rate; evenly spaced low-resolution grayscale samples; near-black samples and identical adjacent samples (possible freeze/hold indicators); optional expected dimensions; and, when --ocr is enabled, full-resolution OCR word boxes sampled every 8 seconds (after the opening transition) near the 1% frame-edge safe margin; low-confidence, tiny, short and icon-like (nearly square) OCR detections are ignored to reduce false positives.

Warnings are review prompts, not automatic rejection. An identical sampled frame can be an intentional hold. The JSON report records sample timestamps and measurable signals.

## Important limitations

OCR only flags recognized word boxes that enter the configured frame-edge margin (1% by default); it is a warning signal, not proof of clipping. It does not detect overlapping captions, missing text, visual-topic mismatch, character continuity, narration synchronization, poor composition, or factual errors. Those require OCR, scene/vision analysis, audio alignment and human review. Keep these separate from this tool's pass/warning/fail status.

## Acceptance usage

Run against every available, correctly identified MP4. Save the JSON report beside the artifact review record. Never mark a baseline episode complete from metadata alone; verify artifact-to-manifest identity and inspect representative frames.
