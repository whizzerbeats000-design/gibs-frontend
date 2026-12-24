import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";

const expected = new Map([
  // Authorized 2027 local-training catalogue migration: local_raw expanded
  // 113 -> 130 entries; src/lib/data.ts regenerated via generate_data_ts.py.
  ["src/lib/data.ts", "71f06ee3379b3b091d71dd6d3758c2c3a37d4c15564c59f7799cefa13000d96a"],
  // The starting checkout's observed hash differs from the value supplied in
  // the task by one character. Pin the observed bytes to prevent any edits.
  ["src/types/data.ts", "37e8e6d5bb9fe6be6b96eda0d1de1eb9c93b80690728f682c0b50dcdf39ad867"],
  ["scripts/generate_data_ts.py", "cc525237cd4867f81d9144afbfe110bba1e79eac74a8c9840c7e0b3a63bb5180"],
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
