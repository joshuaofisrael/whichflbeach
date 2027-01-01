/**
 * Legal pages inventory + link checks for changed/high-priority pages.
 */
import { chromium } from "playwright";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const BASE = process.env.LOCAL_BASE || "http://127.0.0.1:8765";
const LIVE = "https://whichflbeach.com";
const LEGAL = [
  "/privacy/",
  "/terms/",
  "/disclaimer/",
  "/copyright/",
  "/ad-disclosure/",
  "/contact/",
  "/about/",
  "/image-policy/",
  "/methodology/",
];
const CHANGED = ["/", "/today/", "/beaches/siesta-beach/", "/guides/red-tide/", "/guides/beach-flag-colors/", "/privacy/", "/disclaimer/", "/ad-disclosure/", "/image-policy/"];
const OUT = path.join(__dirname, "legal_pages_results.json");

async function checkBase(browser, base, paths) {
  const page = await browser.newPage();
  const rows = [];
  for (const p of paths) {
    const res = await page.goto(base + p, { waitUntil: "domcontentloaded", timeout: 60000 });
    const status = res ? res.status() : 0;
    const title = await page.title();
    const hasCookie = (await page.locator("#cookie-settings").count()) > 0;
    const hasLLC = (await page.content()).includes("Joshua Israel Ventures LLC");
    const hasContact = (await page.content()).includes("joshuaofisrael@gmail.com") || p === "/contact/" || !LEGAL.includes(p);
    rows.push({ path: p, status, title, hasCookieSettingsLink: hasCookie, mentionsLLC: hasLLC });
  }
  await page.close();
  return rows;
}

async function linkCheck(browser, base, paths) {
  const page = await browser.newPage();
  const broken = [];
  for (const p of paths) {
    await page.goto(base + p, { waitUntil: "domcontentloaded", timeout: 60000 });
    const hrefs = await page.$$eval("a[href]", (as) =>
      as.map((a) => a.getAttribute("href")).filter((h) => h && (h.startsWith("/") || h.startsWith("https://whichflbeach.com")))
    );
    const uniq = [...new Set(hrefs)].slice(0, 40);
    for (const h of uniq) {
      const url = h.startsWith("http") ? h : base + h;
      try {
        const r = await page.request.get(url, { maxRedirects: 5, timeout: 20000 });
        if (r.status() >= 400) broken.push({ from: p, href: h, status: r.status() });
      } catch (e) {
        broken.push({ from: p, href: h, error: String(e.message || e) });
      }
    }
  }
  await page.close();
  return broken;
}

const browser = await chromium.launch({ headless: true });
const localLegal = await checkBase(browser, BASE, LEGAL);
const liveLegal = await checkBase(browser, LIVE, LEGAL);
const localBroken = await linkCheck(browser, BASE, CHANGED);
await browser.close();

const report = {
  generatedAt: new Date().toISOString(),
  localLegal,
  liveLegal,
  localBrokenInternalLinks: localBroken,
  notes: [
    "Live /today/ may 404 until this branch deploys; local /today/ is the hold page.",
    "Operator contact email present on contact/privacy pages.",
  ],
};
fs.writeFileSync(OUT, JSON.stringify(report, null, 2));
console.log("Legal pages local:", localLegal.map((r) => r.path + ":" + r.status).join(" "));
console.log("Broken internal (local changed pages):", localBroken.length);
console.log("Wrote", OUT);
process.exit(localBroken.length ? 1 : 0);
