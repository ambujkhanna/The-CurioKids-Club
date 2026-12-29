"""Measured, width-bounded text wrapping for rendered board labels.

The helper is font-agnostic so line fitting can be regression-tested without Skia.
"""
def _split_word(word, measure, size, max_width):
    chunks = []
    current = ""
    for char in word:
        candidate = current + char
        if current and measure(candidate, size) > max_width:
            chunks.append(current)
            current = char
        else:
            current = candidate
    if current:
        chunks.append(current)
    return chunks


def wrap_fit(text, measure, max_width, preferred_size, min_size=18, max_lines=3):
    """Return (font_size, rows); every row fits max_width and no text is discarded.

    Words wrap naturally. An unusually long unbroken token is split by character
    only as a last resort. If the requested line count cannot contain all text,
    additional rows are returned rather than drawing beyond the safe width.
    """
    words = str(text).split()
    if not words:
        return preferred_size, [""]
    floor = max(12, int(min_size))
    for size in range(int(preferred_size), floor - 1, -2):
        rows = []
        row = ""
        for word in words:
            pieces = _split_word(word, measure, size, max_width) if measure(word, size) > max_width else [word]
            for piece in pieces:
                candidate = (row + " " + piece).strip()
                if row and measure(candidate, size) > max_width:
                    rows.append(row)
                    row = piece
                else:
                    row = candidate
        if row:
            rows.append(row)
        if len(rows) <= max(1, int(max_lines)) and all(measure(line, size) <= max_width for line in rows):
            return size, rows
    # Preserve all words and guarantee horizontal safety at the smallest size.
    size = floor
    rows = []
    row = ""
    for word in words:
        pieces = _split_word(word, measure, size, max_width) if measure(word, size) > max_width else [word]
        for piece in pieces:
            candidate = (row + " " + piece).strip()
            if row and measure(candidate, size) > max_width:
                rows.append(row)
                row = piece
            else:
                row = candidate
    if row:
        rows.append(row)
    return size, rows
