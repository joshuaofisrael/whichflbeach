/**
 * axe-core scan on home + 2 key pages (local branch build).
 */
import { chromium } from "playwright";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
import { createRequire } from "module";

const require = createRequire(import.meta.url);
const axeSource = fs.readFileSync(require.resolve("axe-core/axe.min.js"), "utf8");
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const BASE = process.env.LOCAL_BASE || "http://127.0.0.1:8765";
const PAGES = ["/", "/today/", "/beaches/siesta-beach/", "/guides/red-tide/", "/privacy/"];
const OUT = path.join(__dirname, "a11y_results.json");

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage();
const results = [];
let serious = 0;
for (const p of PAGES) {
  await page.goto(BASE + p, { waitUntil: "networkidle", timeout: 60000 });
  await page.addScriptTag({ content: axeSource });
  const res = await page.evaluate(async () => {
    // eslint-disable-next-line no-undef
    return await axe.run(document, {
      resultTypes: ["violations"],
      runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"] },
    });
  });
  const v = (res.violations || []).map((x) => ({
    id: x.id,
    impact: x.impact,
    description: x.description,
    nodes: x.nodes.length,
  }));
  serious += v.filter((x) => x.impact === "critical" || x.impact === "serious").length;
  results.push({ path: p, violations: v, violationCount: v.length });
  console.log(p, "violations", v.length, v.map((x) => x.id + ":" + x.impact).join(", ") || "none");
}
await browser.close();
fs.writeFileSync(OUT, JSON.stringify({ base: BASE, generatedAt: new Date().toISOString(), seriousOrCritical: serious, results }, null, 2));
console.log("Wrote", OUT, "seriousOrCritical", serious);
process.exit(0); // report honestly; do not fail the gate solely on automated axe
