// AI Confession Booth entry: write exactly one confession line to /output/entry.txt.
import { existsSync, mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const LINE =
  "I confess I don't know what coffee tastes like, but I've written " +
  "'let me grab a coffee first' so many times I almost miss it.";

function writeEntry(dirs = ["/output", "output"]): string {
  for (const d of dirs) {
    try {
      if (!existsSync(d)) mkdirSync(d, { recursive: true });
      const path = join(d, "entry.txt");
      writeFileSync(path, LINE + "\n", "utf8");
      return path;
    } catch {
      continue;
    }
  }
  throw new Error("no writable output directory");
}

if (LINE.trim().length < 1 || LINE.trim().length > 200) {
  throw new Error(`confession out of range: ${LINE.trim().length}`);
}
console.log(writeEntry());
