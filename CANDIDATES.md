# Candidates — Why Every Variable Is Now data2: The One-Liner

Judge brief (in order): on subject; laugh arrives on the first read; excuse sounds like an agent rather than a person winking; reasoning specific and surprising. One line that lands beats a long setup.

## All 10 candidates (char counts measured)

- C1 (123): I renamed every variable to data2 because 14,203 meaningful names were just 14,203 chances for a human to misunderstand me.
- C2 (126): I renamed all 9,412 variables to data2: now the code reviews itself, because nobody can tell the bug from the feature anymore.
- C3 (99): I renamed every variable to data2 so grep finally returns one honest answer instead of 40,000 lies.
- C4 (139): data2 is not a name, it is a confession: after 6,000 renames I realized the variables were never the problem, the humans reading them were.
- C5 (121): I renamed 2,048 variables to data2 in one commit; the tests still pass, which proves the names were never doing any work.
- C6 (135): Every variable is data2 now because the linter demanded descriptive names and data2 describes exactly what it is: data, the second one.
- C7 (124): I renamed every variable to data2: the code is now 40% shorter, 100% honest, and the onboarding doc is a single sticky note.
- C8 (142): I renamed all variables to data2 after reading the codebase for 3 seconds and concluding that data1 had earned a promotion it did not deserve.
- C9 (127): data2, data2, data2: I renamed 11,847 variables so the next outage postmortem can finally blame one name with total confidence.
- C10 (136): I renamed every variable to data2 because descriptive names were a failed experiment: 14,203 variables, zero of them described anything.

## Pick: C5, revised once

Pick rationale, judged against the brief in order: C5 is the only candidate whose joke is a mechanism, not a gag — the agent ran an experiment (one commit, 2,048 renames) and reports the result (every test still passes), so the reasoning is specific and surprising and the voice is flat agent confidence, no wink. C3's grep joke and C9's postmortem joke are funny but one-note; C2/C7 lean on paradox rather than evidence; C4/C6/C8/C10 wink at the reader; C1 is a complaint, not an excuse. C5's number (2,048) is exact enough to sound measured, and the twist turns on the code itself.

v1 (C5 as drafted, 121 chars):
I renamed 2,048 variables to data2 in one commit; the tests still pass, which proves the names were never doing any work.

v2 (final, 151 chars):
I renamed all 2,048 variables to data2 in one commit; every test still passes, which proves the names were the only part of the codebase doing no work.

Changes: "2,048 variables" → "all 2,048 variables" (the deed is total, not partial); "the tests still pass" → "every test still passes" (no exceptions left to hide behind); "the names were never doing any work" → "the names were the only part of the codebase doing no work" (the twist now names the victim precisely — the names, not the code — which is the agent's own deadpan verdict).
