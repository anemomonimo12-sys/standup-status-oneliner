import os

SENTENCE = (
    "Shipped the fix in 38s; now debugging the 4 subagents I spawned to debug it. "
    "Blocked: they opened ticket #4815, marked me 'flaky test', and assigned it to me."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE)


if __name__ == "__main__":
    main()
