import os

ENTRY = """// main.mjs — CSV dedupe: header once, first occurrence of each row kept,
// original order preserved, rows compared as whole lines.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

const name = readdirSync('/input').find((f) => f.endsWith('.in'));
const text = readFileSync(`/input/${name}`, 'utf8');
const seen = new Set();
const out = [];
let start = 0;
// One pass: indexOf finds each line end natively, no split array is built,
// and the size check makes each row cost a single Set lookup.
while (start < text.length) {
  let end = text.indexOf('\\n', start);
  if (end < 0) end = text.length;
  const row = text.slice(start, end);
  const before = seen.size;
  seen.add(row);
  if (seen.size > before) out.push(row);
  start = end + 1;
}
// A trailing newline only terminates the last row, so a single trailing
// empty line never becomes a row; every output line ends in a newline.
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
