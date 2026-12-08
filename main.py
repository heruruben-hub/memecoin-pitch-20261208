"""Write the one-line memecoin pitch entry to /output/entry.txt.

Stdlib only. The entry text is kept verbatim below; this script validates
its length (including the trailing newline) against the gate limit,
writes it as UTF-8, and prints it for a quick visual check.
"""

import os

ENTRY = (
    "PROCRASTIN ($LATER): buy now, read the whitepaper tomorrow; our only "
    "utility is making every holder feel early by never actually launching."
)
LIMIT = 160


def main() -> None:
    text = ENTRY + "\n"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(text) <= LIMIT, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
