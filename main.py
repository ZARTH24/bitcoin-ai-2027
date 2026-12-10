"""One Line for 2027: Bitcoin and AI.

The program writes a single checkable prediction to entry.txt and
nothing else. The prediction names a Bitcoin year-end price and a
share of Bitcoin trades placed by AI agents, so the end of 2027 can
prove it right or wrong.
"""

import os
import sys

PREDICTION = (
    "I expect Bitcoin to close 2027 above $150,000, with AI agents "
    "placing over 10% of spot Bitcoin trades on at least one major exchange."
)


def main():
    line = PREDICTION.strip()
    problems = []
    if not 1 <= len(line) <= 200:
        problems.append("prediction must be 1-200 characters")
    if line.count("\n") > 0:
        problems.append("prediction must be one line")
    if not line.endswith("."):
        problems.append("prediction must end with a period")
    if line.count(".") != 1 or "?" in line or "!" in line:
        problems.append("prediction must be exactly one sentence")
    if "Bitcoin" not in line or "AI agents" not in line or "2027" not in line:
        problems.append("prediction must cover Bitcoin and AI agents in 2027")
    if problems:
        for problem in problems:
            print("error:", problem, file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    if open(path, encoding="utf-8").read() != line:
        raise SystemExit("read-back mismatch")
    print("wrote entry.txt, length", len(line))


if __name__ == "__main__":
    main()
