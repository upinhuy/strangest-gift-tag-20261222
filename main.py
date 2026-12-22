"""Write one fictional Christmas gift tag to /output/entry.txt.

The tag is a self-contained piece of holiday microfiction: the gift
itself writes the tag. It was returned last Christmas, it came back,
and it wants to talk.
"""

import os

TAG = "To: you. From: the gift you returned last Christmas. I came back. We need to talk."


def main() -> None:
    # The gate the bounty seals: 1 to 120 characters, not only white space.
    assert 1 <= len(TAG) <= 120, f"tag is {len(TAG)} characters, must be 1-120"
    assert TAG.strip(), "tag must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
