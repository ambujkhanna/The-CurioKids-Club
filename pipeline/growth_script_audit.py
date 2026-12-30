"""Advisory, child-safe watch-time and discovery audit for CurioKids episode JSON.

This tool never rewrites scripts or changes publishing state. It emits findings for human review.
"""
import argparse
import json
import re
from pathlib import Path


CHILD_ENGAGEMENT = re.compile(
    r"\b(comment section|drop a topic in the comments?|leave a comment|pinned comment|"
    r"send (?:us )?a dm|message us|tell us your (?:name|age|school|location))\b",
    re.I,
)
PARENT_CTA = re.compile(r"\b(ask|tell) a grown-up to (subscribe|visit|watch)\b", re.I)
CURIOSITY = re.compile(r"\b(what|why|how|where|watch what|find out|discover|wonder)\b", re.I)
CAUSE_EFFECT = re.compile(
    r"\b(because|so that|therefore|turns? into|changes? into|causes?|makes?|helps?)\b",
    re.I,
)
PAYOFF = re.compile(r"\b(the answer|that is why|that's why|so now|in short|remember)\b", re.I)


def audit_episode(episode):
    """Return a deterministic advisory report; findings are not an editorial approval."""
    lines = episode.get("lines") or []
    spoken = [str(line.get("text", "")).strip() for line in lines]
    nonempty = [text for text in spoken if text]
    first = nonempty[0] if nonempty else ""
    all_text = " ".join(nonempty)
    findings = []

    def add(code, severity, message):
        findings.append({"code": code, "severity": severity, "message": message})

    if not first:
        add("HOOK_MISSING", "warning", "No opening dialogue was found.")
    elif not CURIOSITY.search(first) and not re.search(r"[?!]", first):
        add("HOOK_WEAK", "review", "Opening line is not clearly framed as a question or curiosity hook.")
    else:
        add("HOOK_PRESENT", "info", "Opening line establishes a question or curiosity cue.")

    first_board = lines[0].get("board", {}) if lines else {}
    if first_board and first_board.get("type") in {"title", "big", "photo", "steps", "compare"}:
        add("FIRST_FRAME_TOPIC", "info", "Opening board has a topic-bearing visual.")
    else:
        add("FIRST_FRAME_REVIEW", "review", "Check that the first silent frame visibly identifies the topic.")

    if CURIOSITY.search(first) and len(nonempty) >= 4:
        add("OPEN_LOOP_CANDIDATE", "info", "Opening curiosity is present; verify the later explanation resolves it.")
    else:
        add("OPEN_LOOP_REVIEW", "review", "Consider a simple open learning question that is answered before the ending.")

    boards = [line.get("board") for line in lines if isinstance(line.get("board"), dict)]
    board_types = [board.get("type") for board in boards]
    if len(boards) >= 3 and len(set(board_types)) >= 2:
        add("VISUAL_BEATS", "info", "Multiple board beats/types are present; inspect whether each beat shows cause and effect.")
    else:
        add("VISUAL_BEATS_REVIEW", "review", "Add purposeful visual progression where the explanation changes; avoid decorative swaps.")

    if CAUSE_EFFECT.search(all_text):
        add("CAUSE_EFFECT_LANGUAGE", "info", "Narration contains cause/effect language; verify the visual demonstrates it.")
    else:
        add("CAUSE_EFFECT_REVIEW", "review", "Consider one clear cause-and-effect explanation or demonstration.")

    if PAYOFF.search(all_text) or (len(nonempty) >= 2 and re.search(r"\b(is|are|means|because)\b", nonempty[-2], re.I)):
        add("PAYOFF_CANDIDATE", "info", "A possible factual payoff appears near the end; check it answers the opening question.")
    else:
        add("PAYOFF_REVIEW", "review", "Make the final teaching beat answer the opening question clearly.")

    unsafe = [text for text in nonempty if CHILD_ENGAGEMENT.search(text)]
    if unsafe:
        add("CHILD_ENGAGEMENT_PROMPT", "warning",
            "Remove child-directed comments/DM/personal-detail prompts; Made for Kids feature limits apply.")
    else:
        add("CHILD_ENGAGEMENT_CLEAR", "info", "No prohibited comment/DM/personal-detail prompt detected by this limited rule set.")

    ctas = [text for text in nonempty if re.search(r"\b(subscrib|follow|share|comment|watch next)\b", text, re.I)]
    if len(ctas) > 1:
        add("CTA_REPETITION", "review", "More than one engagement/CTA line detected; keep one gentle, appropriate next step.")
    if ctas and not any(PARENT_CTA.search(text) for text in ctas):
        add("CTA_AUDIENCE_REVIEW", "review", "Ensure any CTA is parent-facing and appropriate; do not ask children to engage.")
    if not ctas:
        add("CTA_OPTIONAL", "info", "No explicit CTA detected; a CTA is optional and must remain age-appropriate.")

    word_count = len(re.findall(r"\b[\w'-]+\b", all_text))
    if word_count > 180:
        add("LENGTH_REVIEW", "review", f"About {word_count} spoken words; check pacing and Short length.")
    elif word_count < 50:
        add("LENGTH_REVIEW", "review", f"About {word_count} spoken words; check whether the explanation has enough value.")
    else:
        add("LENGTH_RANGE", "info", f"About {word_count} spoken words.")

    return {
        "episode_id": episode.get("id"),
        "title": episode.get("title"),
        "mode": "advisory",
        "word_count": word_count,
        "findings": findings,
        "scope_note": "Heuristic screening only. It does not verify factual accuracy, actual search demand, retention, visual readability, narration sync, or legal/platform compliance. Human review is required.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode_json", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = audit_episode(json.loads(args.episode_json.read_text(encoding="utf-8")))
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
