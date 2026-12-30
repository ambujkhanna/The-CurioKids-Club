"""Width-aware grouping for readable word-highlight captions."""

def caption_chunks(words, measure, max_width, max_words=3):
    """Group timed words without letting a phrase exceed its safe pixel width."""
    chunks = []
    current = []

    def display(word):
        token = str(word[0])
        return token if token == "CurioKids" else token.upper()

    def flush():
        if current:
            chunks.append(current[:])
            current.clear()

    for word in words:
        candidate = current + [word]
        phrase = "  ".join(display(item) for item in candidate)
        if current and (len(candidate) > max_words or measure(phrase) > max_width):
            flush()
        current.append(word)
        if str(word[0]).endswith((".", ",", "!", "?")):
            flush()
    flush()
    return chunks
