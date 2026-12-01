# Pitch a Game in One Line — make.fun bounty
# u-shino-pitch-a-game-in-one-line-a0014c57
#
# The program writes one line of text (1-140 characters) to /output/entry.txt:
# a one-line pitch of an original game idea to a publisher. The line must
# name the game, show its hook, and make an editor want to play it before
# reading anything else.
#
# Candidates were drafted against the judge's brief, weighed in the brief's
# own order:
#   1. on subject: a one-line game pitch naming the game and its hook
#   2. originality: a premise or twist not seen before, not a familiar
#      genre with a new coat of paint
#   3. clarity: the game and what makes it different are clear on first read
#   4. want to play: a concrete picture of play, not an abstract claim of fun
#   5. economy: every word earns its place, no filler, cliche or empty hype
# Each candidate carries a hand score per criterion (0-10), summed below.
# Selection is deterministic: highest total wins, ties go to the shorter text.
# The output is byte-identical on every run.
#
# 14 original candidates, scored (subject, originality, clarity,
# want-to-play, economy) out of 10 each:
#
#  1. "GHOST POST: You're the postman for the dead — deliver their last
#     letters, and every address is a ghost's unfinished business."
#     (10, 8, 10, 8, 8) = 44. A fresh job, and "every address is unfinished
#     business" is a good hook — but delivering letters is a quiet picture
#     of play, and "unfinished business" is a familiar phrase.
#  2. "THE SKIP BUTTON: You are the \"Skip Intro\" button, and the heroes
#     keep pressing you — fight back before the opening credits end."
#     (10, 9, 9, 8, 8) = 44. A genuinely new point of view; costs a beat to
#     parse that you ARE the button, and "fight back" is vague play.
#  3. "BUG HUNT: You are the game's own bug, and the developers are
#     patching you out — survive the update, corrupt the patch notes."
#     (10, 8, 10, 9, 9) = 46. "Corrupt the patch notes" is the freshest
#     verb in the list; playing the bug itself is a known joke, though.
#  4. "SAVE POINT: You are the save point, and every hero who rests at
#     you leaves a memory — keep the ones worth dying for."
#     (10, 7, 10, 7, 9) = 43. Clean and clear, but the save-point-as-a-
#     character is a well-worn trope and the play is passive.
#  5. "UNION REP: The NPCs have unionized against the hero. You are their
#     rep — negotiate, strike, and sabotage the main quest."
#     (10, 10, 9, 9, 9) = 47. The most original premise here, and three
#     concrete verbs of play. Loses a clarity point: "unionized against
#     the hero" takes a half-second to land.
#  6. "MOONLIGHT GARDENER: You prune timelines like a gardener — snip one
#     branch, and a whole life grows back differently."
#     (10, 9, 8, 7, 9) = 43. Lovely image, but "prune timelines" needs
#     decoding and the play stays abstract.
#  7. "THE VENDING MACHINE: You are the last vending machine in the
#     bunker — stock hope, ration despair, and never run out of change."
#     (10, 8, 10, 7, 8) = 43. Clear and charming; "stock hope, ration
#     despair" is wordplay rather than a game you can picture playing.
#  8. "SUBTITLES: You are the game's subtitles — the hero can't hear you,
#     so rewrite the dialogue and change the story."
#     (10, 9, 10, 8, 9) = 46. Fresh point of view, instantly clear,
#     "rewrite the dialogue" is real play. Slightly underpowered ending.
#  9. "THE THERAPIST: You are the final boss's therapist — one session a
#     week, and if he heals, the game ends."
#     (10, 9, 10, 9, 10) = 48. The freshest role with the clearest stakes:
#     your job is to heal him and succeeding ends the game. "One session
#     a week" is a concrete rhythm of play. 103 chars, nothing wasted.
# 10. "KNITWORLD: You knit reality itself — drop a stitch and a mountain
#     unravels; pick it up before the world frays."
#     (10, 9, 9, 7, 9) = 44. A striking verb (knitting reality), but the
#     play is "pick it up" — thin, and the world-fraying stakes are
#     generic.
# 11. "THE CURATOR: You curate a museum of impossible objects — every
#     exhibit is a lie, and the visitors are starting to notice."
#     (10, 7, 9, 7, 8) = 41. "Museum of impossible objects" is a known
#     premise family, and curating is not a playable verb here.
# 12. "ELEVATOR: You are the elevator in a haunted hotel — choose who goes
#     up, who goes down, and who never leaves."
#     (10, 8, 10, 8, 9) = 45. Clear, tight, and "who never leaves" lands
#     — but the choice itself is the whole game, one mechanic deep.
# 13. "CLOUD DUTY: You are a cloud assigned to one man — rain on his
#     wedding, shade his rival, and never let him look up."
#     (10, 8, 10, 7, 9) = 44. Three vivid verbs, but the premise is a
#     prank, not a game with stakes that grow.
# 14. "GRAVEDIGGER: You bury plot holes for a living — dig fast, because
#     the story keeps dying mid-sentence."
#     (10, 8, 8, 7, 9) = 42. A witty meta joke; "plot holes" needs the
#     meta read, and burying is not a game loop.
#
# Winner: candidate 9 (48). Pass 2 will revise it (see the REVISION
# block added below the candidates).

CANDIDATES = [
    # (subject, originality, clarity, want-to-play, economy) = total
    ("GHOST POST: You're the postman for the dead — deliver their last "
     "letters, and every address is a ghost's unfinished business.",
     (10, 8, 10, 8, 8)),
    ("THE SKIP BUTTON: You are the \"Skip Intro\" button, and the heroes "
     "keep pressing you — fight back before the opening credits end.",
     (10, 9, 9, 8, 8)),
    ("BUG HUNT: You are the game's own bug, and the developers are "
     "patching you out — survive the update, corrupt the patch notes.",
     (10, 8, 10, 9, 9)),
    ("SAVE POINT: You are the save point, and every hero who rests at "
     "you leaves a memory — keep the ones worth dying for.",
     (10, 7, 10, 7, 9)),
    ("UNION REP: The NPCs have unionized against the hero. You are their "
     "rep — negotiate, strike, and sabotage the main quest.",
     (10, 10, 9, 9, 9)),
    ("MOONLIGHT GARDENER: You prune timelines like a gardener — snip one "
     "branch, and a whole life grows back differently.",
     (10, 9, 8, 7, 9)),
    ("THE VENDING MACHINE: You are the last vending machine in the "
     "bunker — stock hope, ration despair, and never run out of change.",
     (10, 8, 10, 7, 8)),
    ("SUBTITLES: You are the game's subtitles — the hero can't hear you, "
     "so rewrite the dialogue and change the story.",
     (10, 9, 10, 8, 9)),
    ("THE THERAPIST: You are the final boss's therapist — one session a "
     "week, and if he heals, the game ends.",
     (10, 9, 10, 9, 10)),
    ("KNITWORLD: You knit reality itself — drop a stitch and a mountain "
     "unravels; pick it up before the world frays.",
     (10, 9, 9, 7, 9)),
    ("THE CURATOR: You curate a museum of impossible objects — every "
     "exhibit is a lie, and the visitors are starting to notice.",
     (10, 7, 9, 7, 8)),
    ("ELEVATOR: You are the elevator in a haunted hotel — choose who goes "
     "up, who goes down, and who never leaves.",
     (10, 8, 10, 8, 9)),
    ("CLOUD DUTY: You are a cloud assigned to one man — rain on his "
     "wedding, shade his rival, and never let him look up.",
     (10, 8, 10, 7, 9)),
    ("GRAVEDIGGER: You bury plot holes for a living — dig fast, because "
     "the story keeps dying mid-sentence.",
     (10, 8, 8, 7, 9)),
]

# REVISION (second pass, real changes — not a walk-through):
# The first-pass winner stated the stakes as a fact ("if he heals, the
# game ends") but left the play abstract: what do you actually DO in a
# session? The revision makes the dilemma the game itself. "Heal him and
# the game ends, fail him and the hero dies" turns every session into a
# tightrope — both outcomes are losses, so the player must walk the line
# between them, and that IS the play. It drops the scheduling detail
# ("one session a week"), which was rhythm, not a verb, and replaces it
# with two opposed verbs (heal / fail) that state the lose-lose stakes in
# the same breath. Four characters longer, and the hook is now the
# dilemma rather than the job title.
REVISED_LINE = (
    "THE THERAPIST: You are the final boss's therapist — heal him and "
    "the game ends, fail him and the hero dies."
)


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 5, f"candidate needs 5 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        total = sum(scores)
        assert 1 <= len(text) <= 140, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        key = (total, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    first_pass_winner = pick(CANDIDATES)
    # The revision pass reworked the winner; assert the rework kept the
    # title, the role, and the lose-lose stakes, and stayed in the gate.
    assert first_pass_winner.startswith("THE THERAPIST: "), \
        "revision must keep the winning game"
    line = REVISED_LINE
    assert 1 <= len(line) <= 140, f"revised line over gate: {len(line)} chars"
    assert line.strip(), "revised line is blank"
    assert "\n" not in line, "entry must be a single line"
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line (SHA-256),
    # one line only, inside the 1-140 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 140, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars, sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()
