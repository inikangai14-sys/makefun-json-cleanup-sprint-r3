"""Write entry.txt: a Node.js 22 stdlib program (stdin -> stdout).

The program reads a JSON array of records, keeps the first record
for each id, sorts by numeric id ascending, and prints exactly
the resulting JSON array.
"""

import os

ENTRY = r"""// Read every record from stdin as one JSON array.
const fs = require("fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass indexed by id: first record wins, later duplicates
// drop; records stay whole, so every field survives untouched.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort numeric ascending (-10 before -2, never string order).
// Ternary comparator: exact for safe integers, unlike a.id - b.id.
const sortedRecords = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Empty input flows through as []. Print exactly the JSON array.
process.stdout.write(JSON.stringify(sortedRecords));
"""


def main():
    output_dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        output_dirs.append(env_dir)
    if os.path.isdir("/output"):
        output_dirs.append("/output")
    if not output_dirs:
        output_dirs.append(".")

    for output_dir in dict.fromkeys(output_dirs):
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
