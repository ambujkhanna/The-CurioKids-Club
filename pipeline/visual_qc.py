#!/usr/bin/env python3
"""Dependency-light MP4 sanity and sampled-frame QC.

Checks stream metadata, audio presence, and sampled grayscale frames.
This is a first-pass technical QC gate, not OCR, semantic relevance, or editorial
approval. Requires ffprobe and ffmpeg on PATH.
"""
from __future__ import annotations
import argparse
import csv
import json
import math
import statistics
import subprocess
import tempfile
from pathlib import Path


def _run_json(command: list[str]) -> dict:
    result = subprocess.run(command, check=True, capture_output=True, text=True, timeout=60)
    return json.loads(result.stdout)


def parse_frame_rate(value: str) -> float:
    try:
        numerator, denominator = str(value).split("/", 1)
        denominator = float(denominator)
        return float(numerator) / denominator if denominator else 0.0
    except (ValueError, ZeroDivisionError):
        return 0.0


def probe_media(path: str, ffprobe: str = "ffprobe") -> dict:
    data = _run_json([ffprobe, "-v", "error", "-show_streams", "-show_format", "-of", "json", path])
    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if video is None:
        raise ValueError("no video stream found")
    duration = float(video.get("duration") or data.get("format", {}).get("duration") or 0)
    rate = video.get("avg_frame_rate") or video.get("r_frame_rate") or "0/1"
    fps = parse_frame_rate(rate)
    return {
        "duration_seconds": round(duration, 3),
        "width": int(video.get("width") or 0),
        "height": int(video.get("height") or 0),
        "fps": round(fps, 3),
        "video_codec": video.get("codec_name"),
        "audio_present": audio is not None,
        "audio_codec": audio.get("codec_name") if audio else None,
        "format": data.get("format", {}).get("format_name"),
    }


def sample_times(duration: float, interval: float, limit: int = 120) -> list[float]:
    if duration <= 0 or interval <= 0:
        return []
    requested = max(1, int(math.ceil(duration / interval)))
    count = min(limit, requested)
    step = duration / count if requested > limit else interval
    offset = min(0.25, step / 4)
    # Avoid seeking into the encoder's final incomplete GOP/frame interval.
    # ffprobe duration may extend a fraction beyond the final decodable frame.
    safe_end = max(0.0, duration - min(1.0, max(0.25, step)))
    values = [round(min(safe_end, i * step + offset), 3) for i in range(count)]
    return sorted(set(values))


def ocr_sample_times(duration: float, interval: float = 8.0) -> list[float]:
    """Sample OCR after the opening transition, then at a lower-cost interval."""
    if duration <= 0 or interval <= 0:
        return []
    current = min(2.0, duration / 2)
    times = []
    while current < duration:
        times.append(round(current, 3))
        current += interval
    final_sample = round(max(0.0, duration - 1.5), 3)
    if times and times[-1] < final_sample:
        times.append(final_sample)
    return times


def decode_sample(path: str, at: float, ffmpeg: str = "ffmpeg",
                  width: int = 64, height: int = 36) -> bytes:
    command = [
        ffmpeg, "-v", "error", "-ss", str(at), "-i", path,
        "-frames:v", "1", "-vf", "scale=" + str(width) + ":" + str(height) + ":flags=area,format=gray",
        "-f", "rawvideo", "-pix_fmt", "gray", "pipe:1",
    ]
    result = subprocess.run(command, check=True, capture_output=True, timeout=30)
    expected = width * height
    if len(result.stdout) != expected:
        raise ValueError("sample at %.3fs returned %d bytes; expected %d" % (at, len(result.stdout), expected))
    return result.stdout


def frame_stats(frame: bytes) -> dict:
    if not frame:
        raise ValueError("empty frame sample")
    values = list(frame)
    return {
        "mean_luma": round(statistics.fmean(values), 2),
        "std_luma": round(statistics.pstdev(values), 2),
        "near_black_ratio": round(sum(v < 16 for v in values) / len(values), 4),
    }


def frame_delta(previous: bytes, current: bytes) -> float:
    if len(previous) != len(current) or not previous:
        raise ValueError("frame samples must be non-empty and equal length")
    return statistics.fmean(abs(a - b) for a, b in zip(previous, current))


def parse_ocr_tsv(tsv: str, min_confidence: float = 60.0,
                  min_width: int = 12, min_height: int = 12) -> list[dict]:
    """Parse Tesseract TSV into confident word boxes."""
    words = []
    reader = csv.DictReader(tsv.splitlines(), delimiter="\t")
    for row in reader:
        if row.get("level") != "5":
            continue
        text = (row.get("text") or "").strip()
        try:
            confidence = float(row.get("conf") or -1)
            box = {
                "left": int(row["left"]), "top": int(row["top"]),
                "width": int(row["width"]), "height": int(row["height"]),
            }
        except (KeyError, TypeError, ValueError):
            continue
        normalized_text = "".join(char for char in text if char.isalnum())
        aspect_ratio = box["width"] / max(1, box["height"])
        if (len(normalized_text) >= 3 and confidence >= min_confidence
                and box["width"] >= min_width and box["height"] >= min_height
                and aspect_ratio >= 1.5):
            words.append({"text": text, "confidence": round(confidence, 1), **box})
    return words


def edge_text_boxes(words: list[dict], width: int, height: int,
                    safe_margin: float = 0.01) -> list[dict]:
    """Return OCR words whose bounding boxes enter the frame's unsafe edge margin."""
    margin_x = int(width * safe_margin)
    margin_y = int(height * safe_margin)
    return [
        word for word in words
        if word["left"] < margin_x or word["top"] < margin_y
        or word["left"] + word["width"] > width - margin_x
        or word["top"] + word["height"] > height - margin_y
    ]


def ocr_sample(path: str, at: float, width: int, height: int,
               ffmpeg: str = "ffmpeg", tesseract: str = "tesseract",
               language: str = "eng", safe_margin: float = 0.01, psm: int = 6) -> dict:
    """Run optional full-resolution OCR on one frame and check text safe areas."""
    handle = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
    image_path = handle.name
    handle.close()
    try:
        subprocess.run([
            ffmpeg, "-v", "error", "-i", path, "-ss", str(at),
            "-frames:v", "1", "-y", image_path,
        ], check=True, capture_output=True, timeout=30)
        result = subprocess.run([
            tesseract, image_path, "stdout", "-l", language, "--psm", str(psm), "tsv",
        ], check=True, capture_output=True, text=True, timeout=30)
        words = parse_ocr_tsv(result.stdout)
        edge = edge_text_boxes(words, width, height, safe_margin)
        return {
            "time_seconds": at,
            "word_count": len(words),
            "edge_text_box_count": len(edge),
            "edge_text": [word["text"] for word in edge[:12]],
            "edge_text_boxes": edge[:12],
        }
    finally:
        try:
            import os
            os.unlink(image_path)
        except OSError:
            pass


def inspect_video(path: str, sample_interval: float = 2.0,
                  expected_size: tuple[int, int] | None = None,
                  ffprobe: str = "ffprobe", ffmpeg: str = "ffmpeg",
                  enable_ocr: bool = False, ocr_lang: str = "eng",
                  safe_margin: float = 0.01, tesseract: str = "tesseract",
                  ocr_interval: float = 8.0, ocr_psm: int = 6) -> dict:
    media = probe_media(path, ffprobe=ffprobe)
    errors: list[str] = []
    warnings: list[str] = []
    if media["duration_seconds"] <= 0:
        errors.append("video duration is missing or zero")
    if media["width"] <= 0 or media["height"] <= 0:
        errors.append("video dimensions are invalid")
    if not media["audio_present"]:
        errors.append("audio stream is missing")
    if media["fps"] <= 0:
        errors.append("frame rate is missing or invalid")
    elif media["fps"] < 20:
        warnings.append("low frame rate: %.3f fps" % media["fps"])
    if expected_size and (media["width"], media["height"]) != tuple(expected_size):
        warnings.append(
            "dimensions are %dx%d; expected %dx%d" %
            (media["width"], media["height"], expected_size[0], expected_size[1])
        )
    samples = []
    previous = None
    for at in sample_times(media["duration_seconds"], sample_interval):
        frame = decode_sample(path, at, ffmpeg=ffmpeg)
        stats = frame_stats(frame)
        sample = {"time_seconds": at, **stats}
        if stats["near_black_ratio"] >= 0.98 and stats["std_luma"] < 5:
            sample["near_black"] = True
        if previous is not None:
            delta = frame_delta(previous, frame)
            sample["mean_delta_from_previous"] = round(delta, 3)
            if delta <= 0.25:
                sample["same_as_previous_sample"] = True
        samples.append(sample)
        previous = frame
    black = [s for s in samples if s.get("near_black")]
    frozen = [s for s in samples if s.get("same_as_previous_sample")]
    if black:
        warnings.append(
            "%d sampled frame(s) are nearly black; inspect timestamps %s" %
            (len(black), ", ".join(str(s["time_seconds"]) for s in black[:8]))
        )
    if frozen:
        warnings.append(
            "%d adjacent sample pair(s) look identical; these may be intentional holds" % len(frozen)
        )
    if not samples:
        errors.append("no frames could be sampled")

    ocr_samples = []
    if enable_ocr:
        if ocr_interval <= 0:
            errors.append("OCR interval must be positive")
        elif not 0 <= safe_margin < 0.2:
            errors.append("safe margin must be between 0 and 0.2")
        else:
            for at in ocr_sample_times(media["duration_seconds"], ocr_interval):
                ocr = ocr_sample(
                    path, at, media["width"], media["height"],
                    ffmpeg=ffmpeg, tesseract=tesseract,
                    language=ocr_lang, safe_margin=safe_margin, psm=ocr_psm,
                )
                ocr_samples.append(ocr)
            edge_count = sum(s["edge_text_box_count"] for s in ocr_samples)
            if edge_count:
                warnings.append(
                    "%d OCR text box(es) enter the %.0f%% frame-edge safe margin; inspect sampled frames" %
                    (edge_count, safe_margin * 100)
                )
    return {
        "file": str(Path(path)),
        "status": "fail" if errors else ("warning" if warnings else "pass"),
        "media": media,
        "sample_interval_seconds": sample_interval,
        "sampled_frame_count": len(samples),
        "samples": samples,
        "ocr_enabled": enable_ocr,
        "ocr_samples": ocr_samples,
        "errors": errors,
        "warnings": warnings,
        "scope_note": (
            "Automated technical screening only. It does not verify OCR/text clipping, "
            "topic relevance, narration synchronization, visual aesthetics, or factual accuracy."
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="MP4 or other ffprobe-readable video")
    parser.add_argument("--sample-interval", type=float, default=2.0)
    parser.add_argument("--expect-width", type=int)
    parser.add_argument("--expect-height", type=int)
    parser.add_argument("--json-out")
    parser.add_argument("--ocr", action="store_true", help="run optional Tesseract OCR and flag text near frame edges")
    parser.add_argument("--ocr-lang", default="eng")
    parser.add_argument("--safe-margin", type=float, default=0.01)
    parser.add_argument("--ocr-interval", type=float, default=8.0)
    parser.add_argument("--ocr-psm", type=int, default=6)
    parser.add_argument("--tesseract", default="tesseract")
    parser.add_argument("--strict", action="store_true",
                        help="return non-zero for warnings as well as errors")
    parser.add_argument("--ffprobe", default="ffprobe")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args(argv)
    if (args.expect_width is None) != (args.expect_height is None):
        parser.error("--expect-width and --expect-height must be supplied together")
    try:
        report = inspect_video(
            args.video, sample_interval=args.sample_interval,
            expected_size=(args.expect_width, args.expect_height)
            if args.expect_width is not None else None,
            ffprobe=args.ffprobe, ffmpeg=args.ffmpeg,
            enable_ocr=args.ocr, ocr_lang=args.ocr_lang,
            safe_margin=args.safe_margin, tesseract=args.tesseract,
            ocr_interval=args.ocr_interval, ocr_psm=args.ocr_psm,
        )
    except (OSError, ValueError, subprocess.SubprocessError, json.JSONDecodeError) as exc:
        report = {"file": args.video, "status": "fail", "errors": [str(exc)], "warnings": []}
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    print(rendered)
    if args.json_out:
        Path(args.json_out).write_text(rendered + "\n", encoding="utf-8")
    if report["status"] == "fail" or (args.strict and report["warnings"]):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
