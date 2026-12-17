"""The One Reply That Ends Any Group-Chat Argument.

Writes a single message (14 words) to /output/entry.txt.

Design notes: the field is saturated with mock-court rulings, snack
adjournments, "next person to type hosts dinner" penalties and
"mom has entered the chat" threats. This line picks a fresher,
universally lived-in angle instead: every group chat has lurkers who
never type, and the moment one of them starts typing, everyone feels
the argument has gone too far. The receipts detail ("read everything
since 2019") adds a specific, slightly threatening laugh, and the
closing "Truce?" gives the chat an actual off-ramp, so the message
does not just joke about ending the argument -- it ends it.
"""

import os

LINE = (
    "The lurkers are typing now. "
    "They've read everything since 2019 and kept receipts. Truce?"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
