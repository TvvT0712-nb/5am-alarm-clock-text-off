"""The 5 A.M. Alarm Clock Text-Off entry for make.fun.

One short funny line: the text an alarm clock sends its owner at 5 A.M.,
ending with a period, written to /output/entry.txt (1-140 characters).

A small original candidate pool is scored against the published judge
brief, in its stated order: (1) unmistakably an alarm clock texting at
5 A.M., (2) a fresh, surprising laugh (the judge has heard every snooze
button joke twice, so no snooze material, no tired puns, no plain
complaints about being tired), (3) reads like one text message from a
machine, a single short line ending with a period, (4) the voice of a
cheerful, faintly smug appliance that knows exactly what it is doing to
your morning, (5) lands on the first read with no setup to work out.

Reverse rounds against the generic field: most entries will plead,
threaten, or riff on the snooze button, coffee as life support, "five
more minutes", or the bed's betrayal. Those mechanisms are crowded and
predictable, so they are scored down on freshness even when tidy. The
winning mechanism inverts the hierarchy instead: every other morning
authority (rooster, sun) has failed to show up, and the little appliance
is smugly the only reliable employee left -- on topic, one concrete
scene, instant read, and the punch is the clock's own pride.
"""
import os

# Each candidate: (line, (on_topic, freshness, one_text, smug_voice, first_read))
CANDIDATES = [
    # Round 1 pool.
    ("It's 5 A.M. The rooster called in sick, the sun overslept, and "
     "management sent its most reliable employee: me.",
     (5, 5, 5, 5, 5)),
    ("Good morning. Yesterday's you booked this wake-up, left no forwarding "
     "address for complaints, and I am delighted to deliver it.",
     (5, 5, 4, 5, 4)),
    ("Good morning. I have already told the coffee machine you are on your "
     "way, and it would be rude to make a liar of me.",
     (5, 4, 5, 5, 5)),
    ("Good morning. Your dreams have been cancelled due to a scheduling "
     "conflict with me.",
     (5, 4, 5, 4, 5)),
    ("Wake up. The birds are still asleep, which makes me the early bird "
     "and you, technically, the worm.",
     (4, 4, 5, 5, 4)),
    ("Good morning. I practiced this beep all night, and I will be taking "
     "questions never.",
     (4, 4, 5, 5, 5)),
    ("It's 5. Your pillow has filed a restraining order, effective "
     "immediately.",
     (4, 4, 5, 3, 5)),
    ("Good morning. The moon just clocked out and left me in charge.",
     (4, 4, 5, 5, 5)),
    ("Good morning. I have been awake since 4:59 rehearsing this, and the "
     "performance is going perfectly.",
     (5, 4, 4, 5, 4)),
    ("Rise and shine. The sun is not up yet, but I got tired of waiting "
     "for a co-host.",
     (5, 3, 5, 4, 5)),
    ("Good morning. I checked, and the bed has no further updates for you.",
     (4, 4, 5, 4, 4)),
    ("It's 5 A.M. I have prepared a small concert; attendance is mandatory "
     "and the encore is also me.",
     (5, 3, 4, 5, 4)),
    ("Good morning. I have been counting your sheep and they have "
     "unionized.",
     (4, 3, 5, 3, 4)),
    ("Good morning. I am legally required to tell you this was your idea.",
     (4, 4, 5, 4, 5)),
    ("Wake up. Somewhere a farmer is impressed and does not know why.",
     (3, 4, 5, 3, 4)),
    ("Good morning. Gravity has been notified and is standing by.",
     (3, 3, 5, 3, 4)),
    ("It's 5. Please applaud; I have been silent for seven hours and it "
     "was very hard.",
     (5, 4, 4, 5, 4)),
    ("Good morning. Your future self sent me; he says thanks, and also "
     "sorry.",
     (4, 3, 5, 3, 4)),
    # Crowded generic mechanisms, kept in the pool to be beaten honestly:
    # snooze pleading, coffee life support, bed betrayal, tired complaint.
    ("Good morning. Hit snooze again and I will tell everyone what time "
     "you actually got up.",
     (5, 1, 5, 4, 5)),
    ("Wake up. Coffee is not coming to save you until you come to save "
     "the coffee.",
     (4, 2, 5, 3, 4)),
    ("Good morning. Your bed is warm, loyal, and completely out of "
     "arguments.",
     (4, 2, 5, 3, 5)),
    ("It's 5 A.M. and neither of us wants this, but only one of us has a "
     "button.",
     (5, 2, 5, 4, 5)),
    # Round 2 challengers: variants of the top three mechanisms, tightened.
    # The rooster/sun line wins because both failures are morning-specific
    # (criterion 1), the third beat is the clock's pride (criterion 4),
    # and nothing needs working out (criterion 5). Dropping "It's 5 A.M."
    # loses the on-topic anchor; adding "Good morning" before it blurs
    # the punch, so both variants score below the winner.
    ("The rooster called in sick, the sun overslept, and management sent "
     "its most reliable employee: me.",
     (4, 5, 5, 5, 5)),
    ("Good morning. The rooster called in sick and the sun is running "
     "late, so management sent its most reliable employee: me.",
     (5, 5, 4, 5, 5)),
    ("It's 5 A.M. The rooster called in sick, the sun overslept, and I am "
     "the only one who showed up.",
     (5, 4, 5, 4, 5)),
    ("Good morning. Yesterday's you set me, named me '5am grind', and "
     "left no forwarding address for complaints.",
     (5, 4, 4, 4, 4)),
    ("Good morning. I told the coffee machine you were coming; do not "
     "make a liar of me.",
     (5, 4, 5, 5, 4)),
    # Round 3 challengers: fresh mechanisms tried against the winner.
    # Each is funny, but each either drifts off the 5 A.M. text frame,
    # needs a beat of working out, or ends on someone other than the
    # smug appliance, so the winner stands.
    ("Good morning. I dimmed the entire sky just to make my entrance.",
     (4, 4, 5, 5, 5)),
    ("It's 5 A.M. Your dreams were lovely; I have taken them hostage "
     "until tonight.",
     (5, 3, 5, 4, 5)),
    ("Good morning. Breakfast is not ready, but disappointment is being "
     "served.",
     (4, 3, 5, 4, 5)),
    ("Wake up. I brought receipts: you set me, you tested me, and you "
     "thanked me in advance.",
     (4, 4, 4, 5, 4)),
    # Round 4 challengers (main-agent reverse round): the winner's three
    # beats are each load-bearing, so these probe dropping the employee
    # framing and swapping the sun for the moon; both land softer.
    ("It's 5 A.M. The rooster called in sick, the sun overslept, and "
     "somehow the clock is the adult in the room.",
     (5, 5, 5, 4, 5)),
    ("It's 5 A.M. The moon clocked out, the rooster never clocked in, "
     "and I am the whole morning shift.",
     (5, 4, 5, 5, 4)),
]

WEIGHTS = (30, 25, 20, 15, 10)


def score(scores):
    """Weighted judge-brief score; earlier criteria weigh most."""
    return sum(s * w for s, w in zip(scores, WEIGHTS)) / sum(WEIGHTS)


def choose():
    """Return the highest-scored candidate line."""
    return max(CANDIDATES, key=lambda c: score(c[1]))[0]


def write_entry(path="/output/entry.txt"):
    line = choose()
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    assert line.endswith(".")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
