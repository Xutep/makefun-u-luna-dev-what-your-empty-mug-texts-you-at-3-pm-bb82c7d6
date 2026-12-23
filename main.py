import os

MESSAGE = (
    "3pm. it's me, your mug \u2014 empty since noon, ring on your desk, "
    "judging your inbox. please, one refill and i'll pretend i never "
    "saw those 47 unread emails."
)


def main():
    assert 1 <= len(MESSAGE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
