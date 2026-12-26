"""One line you say to your alarm clock, 160 characters — make.fun entry.

Judge order: a line spoken to the alarm first, then a specific bargain,
threat or lie only a half-asleep person would make, then instant
recognition, deadpan, compact. Neighbours will snooze-bargain with
tomorrow-you; this line outsources the bad news to the clock itself.
The leverage is a real, legible household fact: Mili, 4.5 kilos of
Teddy, asleep on the speaker's chest, whose 7 a.m. walk is the thing
that cannot be replaced once cancelled. No explaining clause after
the sting.
"""
import os


def get_line():
    witness = "Tell Mili, 4.5 kilos of Teddy asleep on my chest, "
    # Revision: the verdict lands on the clock, not the dog — the last
    # three words hand the cancellation to the alarm, so the threat
    # stays deadpan and nothing explains it afterwards.
    charge = "that you are why his 7 a.m. walk is cancelled. "
    verdict = "You tell him."
    return witness + charge + verdict


def main():
    line = get_line()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
