"""Your Dog's One-Line Yelp Review of Living With You — Kiko entry.

Writes one line (at most 199 characters) to /output/entry.txt.
The dog reviews its human like a tenant reviewing a landlord:
slow morning service, misplaced apologies, excellent amenities.
Stdlib only.
"""

import os

RATING = "★★★★☆"
MAX_CHARS = 199


def review():
    """Assemble the review from its three beats: rating, complaint, return."""
    complaint = (
        "Slow service: my 6 a.m. bathroom request gets 'five more minutes,' "
        "he apologizes to tables he bumps—never to me"
    )
    amenity = "but warm-laundry naps and ear rubs keep this tenant renewing."
    line = f"{RATING} {complaint}—{amenity}"
    assert len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(review())


if __name__ == "__main__":
    main()
