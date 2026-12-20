"""The backup plan for the day the Wi-Fi dies, in one sentence."""

import os

PLAN = (
    "When the Wi-Fi dies, we will finally meet the mysterious people "
    "who live in our house and call themselves family."
)


def run():
    # No links, no handles: the joke has to survive offline too.
    sentence = PLAN.strip()
    assert sentence.endswith(".") and sentence.count(".") == 1
    assert "http" not in sentence and "@" not in sentence
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(sentence + "\n")


if __name__ == "__main__":
    run()
