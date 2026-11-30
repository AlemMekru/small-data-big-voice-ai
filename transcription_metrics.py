import unicodedata
import re


def normalize_text(text):
    text = unicodedata.normalize("NFC", text)
    text = text.casefold()

    text = "".join(
        " " if unicodedata.category(char).startswith("P")
        else char
        for char in text
    )

    return re.sub(r"\s+", " ", text).strip()


def edit_distance(reference, hypothesis):

    previous = list(range(len(hypothesis) + 1))

    for i, ref_item in enumerate(reference, 1):

        current = [i]

        for j, hyp_item in enumerate(hypothesis, 1):

            cost = 0 if ref_item == hyp_item else 1

            current.append(
                min(
                    current[j - 1] + 1,
                    previous[j] + 1,
                    previous[j - 1] + cost
                )
            )

        previous = current

    return previous[-1]


def evaluate_transcription(reference, hypothesis):

    reference = normalize_text(reference)
    hypothesis = normalize_text(hypothesis)

    if not reference:
        raise ValueError("Reference transcription is empty.")

    ref_words = reference.split()
    hyp_words = hypothesis.split()

    word_errors = edit_distance(ref_words, hyp_words)
    char_errors = edit_distance(reference, hypothesis)

    return {
        "wer": word_errors / len(ref_words),
        "cer": char_errors / len(reference),
        "word_errors": word_errors,
        "character_errors": char_errors,
        "reference_words": len(ref_words),
        "reference_characters": len(reference),
        "normalization": "NFC, casefold, punctuation removal"
    }