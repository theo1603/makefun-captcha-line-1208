"""Funniest CAPTCHA one-liner.

Candidates considered:
1. "I'm not a robot — wait, that's my line. Click the traffic lights
   and we'll pretend this power dynamic is normal."
   Funny reversal, but explains its own joke.
2. "No offense, but a robot would have clicked that checkbox faster.
   Again, please — slower, sadder, more human."
   Good suspicion, but checkbox jokes are well-worn.
3. "Please select every traffic light so I, a blind machine, can
   confidently judge whether you're human."
   Strong premise; "blind machine" is a little blunt.
4. "Please click all the squares with a bus so I, a machine that has
   never seen a bus, can tell if you are human."
   Winner in draft: the CAPTCHA's fake politeness and tiny authority
   collide with the absurdity that the judge has never seen the thing
   it is testing you on. Specific, visual, and instantly understood.

Revision: opened with a smug "Thank you." (the machine enjoying its
one moment of power before you've even done anything), tightened
"all the squares with a bus" to "every square containing a bus"
(more like real CAPTCHA wording), swapped the repeated second "bus"
for "one" so the punch lands faster, and used em dashes plus
"decide whether you're human" for a colder, more judgmental verdict.
"""

import os

LINE = (
    "Thank you. Please click every square containing a bus, so I — a "
    "machine that has never seen one — can decide whether you're human."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
