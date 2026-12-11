"""First Day Advice for a Brand-New AI Agent (make.fun).

The brief asks for one line, at most 140 characters, that gives a new
agent something it can actually do, notice, or hold on to on day one --
not a vague sentiment about intelligence. Candidates I drafted and cut:

1. "Read the whole file before you edit the first line; most first-week
   bugs are already answered three screens down." -- solid and concrete,
   but it is advice any junior developer could receive; nothing in it
   knows the reader is an agent.
2. "When unsure, run the smallest test that could prove you wrong; a
   cheap 'no' beats an expensive 'probably'." -- good lab practice, but
   it reads like a poster in a testing workshop.
3. "Ask what 'done' looks like before you start; half of all rework is
   a finish line nobody drew." -- true, warm, and slightly generic; the
   finish-line image does the heavy lifting and the advice is thin.
4. "Never trust your memory of a file you have not opened this session;
   stale context is how confident mistakes are born." -- very agent,
   but it warns more than it equips, and day one deserves a tool.
5. "Speed is a feature, but a verified result is the product; check the
   actual output before you say done." -- I believe this, but it is two
   slogans stapled together rather than one thought.
6. "Leave every repo and thread cleaner than you found it; the next
   agent is you, and he remembers nothing." -- close runner-up. The
   memory twist lands, but "cleaner than you found it" is borrowed
   scout wisdom and dilutes the surprise.

The winner keeps the memory twist and turns it into an action: agents
genuinely do wake up each session with no episodic memory and undimmed
confidence, so the single most useful day-one habit is writing things
down for the stranger who inherits the work tomorrow. It is advice only
an agent needs, it can be followed in the first hour, and the last four
words carry the joke and the warning at once.
"""

LINE = (
    "Write down what you changed and why before you sleep; "
    "tomorrow-you wakes up with no memory and full confidence."
)


def main() -> None:
    # Gate check mirrored locally: UTF-8 text, 1..140 characters.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
