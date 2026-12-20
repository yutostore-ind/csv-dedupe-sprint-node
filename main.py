import os

ENTRY = """// main.mjs — CSV dedupe: header once, first occurrence of each row
// kept in original order, rows compared as whole lines.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

const name = readdirSync('/input').find((f) => f.endsWith('.in'));
const lines = readFileSync(`/input/${name}`, 'utf8').split('\\n');
// A trailing newline only terminates the last row: drop the single
// trailing empty element so it never becomes a row of its own.
if (lines[lines.length - 1] === '') lines.pop();
const seen = new Set();
const out = [];
// One pass over whole lines; the size check makes each row cost a
// single Set lookup, and first occurrences keep their original order.
for (const row of lines) {
  const before = seen.size;
  seen.add(row);
  if (seen.size > before) out.push(row);
}
// Every output line ends in a newline.
writeFileSync(`/output/${name.slice(0, -3)}.out`,
  out.length ? out.join('\\n') + '\\n' : '');
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
