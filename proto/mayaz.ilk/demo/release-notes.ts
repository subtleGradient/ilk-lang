// Run with `bun release-notes.ts [commits.txt|-]`. No npm dependencies.
import { $ } from "bun";
import { fileURLToPath } from "node:url";

const runner = fileURLToPath(new URL("../bin/mayaz", import.meta.url));
const sections = new Map([
  ["feature", "Added"],
  ["bug fix", "Fixed"],
  ["documentation", "Documentation"],
  ["CI and tests", "Internal"],
]);
const sample = [
  "Add a dark mode toggle to settings",
  "Fix a crash when opening a PDF attachment",
  "Document the database migration workflow in the README",
  "Switch the test job to use the shared CI cache",
  "Update sync handling",
].join("\n");

const args = Bun.argv.slice(2);
if (args.length > 1 || args[0] === "--help" || args[0] === "-h") {
  console.log("Usage: bun release-notes.ts [commits.txt|-] (one commit subject per line)");
  process.exit(args.length > 1 ? 2 : 0);
}

try {
  const source = args[0];
  let text = sample;
  if (source === "-") {
    text = await Bun.stdin.text();
  } else if (source !== undefined) {
    text = await Bun.file(source).text();
  }
  const subjects = text.split(/\r?\n/).map((line) => line.trim()).filter(Boolean);
  if (!subjects.length) throw new Error("input contains no commit subjects");

  const headings = [...sections.values(), "Needs review"];
  const groups = new Map(headings.map((heading) => [heading, [] as string[]]));
  const question = "What category should this change appear under in the changelog?";
  const options = [...sections.keys()];
  for (const subject of subjects) {
    const result = await $`${runner} decide --engine cpu --json ${question} ${options} ${`--state=${subject}`}`.quiet().nothrow();
    if (result.exitCode !== 0) {
      throw new Error(result.stderr.toString().trim() || `mayaz exited with code ${result.exitCode}`);
    }
    const { choice, confidence } = result.json() as {
      choice: string;
      confidence: number;
    };
    const section = confidence >= 0.55 ? sections.get(choice) ?? "Needs review" : "Needs review";
    groups.get(section)!.push(subject);
  }

  console.log("# Draft release notes");
  for (const [heading, entries] of groups) {
    if (!entries.length) continue;
    console.log(`\n## ${heading}`);
    for (const subject of entries) console.log(`- ${subject}`);
  }
} catch (error) {
  console.error(`release-notes: ${error instanceof Error ? error.message : error}`);
  process.exitCode = 1;
}
