const { mkdirSync, readFileSync, writeFileSync } = require("node:fs");
const { join } = require("node:path");

const entry: string = readFileSync(join(__dirname, "pitch.txt"), "utf8").replace(
  /[\r\n]+$/,
  "",
);
const characterCount = Array.from(entry).length;

if (!entry.trim() || characterCount < 1 || characterCount > 160) {
  throw new Error("The pitch must be nonblank and contain 1 to 160 characters.");
}

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", entry, "utf8");
