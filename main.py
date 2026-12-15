import os

# The 5 A.M. Alarm Clock Text-Off entry.
# Not another snooze joke: the clock has read the
# calendar, done the maths on the day ahead, and
# texted like a friend staging a small intervention.
# Ends with a period, as the brief asks.
# Revision: kept the deadpan "frankly" -- the clock
# is not angry, it is disappointed, which is worse.
LINE = (
    "Good morning. I have seen your calendar, and "
    "frankly, we both deserve a better life."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
