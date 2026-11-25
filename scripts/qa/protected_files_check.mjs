import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";

const expected = new Map([
  ["src/lib/data.ts", "910ff4d75ad3110aa3062e0fbc3e6ea73074d0004a53780c35a961cef64dbde7"],
  // The starting checkout's observed hash differs from the value supplied in
  // the task by one character. Pin the observed bytes to prevent any edits.
  ["src/types/data.ts", "37e8e6d5bb9fe6be6b96eda0d1de1eb9c93b80690728f682c0b50dcdf39ad867"],
  ["scripts/generate_data_ts.py", "f44750038aeab91310da3300193080c999bc95c33050cb2a8c7f2151502319f3"],
]);

let failed = false;
for (const [file, hash] of expected) {
  const actual = createHash("sha256").update(readFileSync(file)).digest("hex");
  if (actual !== hash) {
    console.error(`FAIL protected file changed: ${file} (${actual})`);
    failed = true;
  } else {
    console.log(`PASS protected file unchanged: ${file}`);
  }
}
if (failed) process.exitCode = 1;
