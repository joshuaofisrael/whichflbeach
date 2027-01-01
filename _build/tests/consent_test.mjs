/**
 * Consent gate test for whichflbeach.com (local branch build + live).
 * Records third-party analytics/ad requests, cookies, localStorage for:
 * first load, after Reject, after withdraw+Reject, after Accept, and with Sec-GPC: 1.
 * Contexts: US (en-US, America/New_York) and EEA-like (de-DE, Europe/Berlin).
 * Note: real geo-IP cannot be simulated.
 */
import { chromium } from "playwright";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const OUT = path.join(__dirname, "consent_results.json");
const TRACK =
  /googletagmanager|google-analytics|googleads|pagead2|adsbygoogle|doubleclick|fundingchoices|googlesyndication|static\.cloudflareinsights\.com\/beacon/i;

const TARGETS = [
  { name: "local", base: process.env.LOCAL_BASE || "http://127.0.0.1:8765" },
  { name: "live", base: "https://whichflbeach.com" },
];

const CONTEXTS = [
  { name: "US", locale: "en-US", timezoneId: "America/New_York" },
  { name: "EEA-like", locale: "de-DE", timezoneId: "Europe/Berlin" },
];

function emptySnap() {
  return { thirdPartyRequests: [], cookies: [], localStorage: {} };
}

async function snap(page, reqs) {
  const cookies = await page.context().cookies();
  const localStorage = await page.evaluate(() => {
    const o = {};
    try {
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        o[k] = localStorage.getItem(k);
      }
    } catch (e) {}
    return o;
  });
  return {
    thirdPartyRequests: [...reqs],
    cookies: cookies.map((c) => ({ name: c.name, domain: c.domain })),
    localStorage,
  };
}

async function runScenario(browser, base, ctx, extraHeaders = {}, label) {
  const context = await browser.newContext({
    locale: ctx.locale,
    timezoneId: ctx.timezoneId,
    extraHTTPHeaders: extraHeaders,
  });
  const page = await context.newPage();
  const reqs = [];
  page.on("request", (r) => {
    const u = r.url();
    if (TRACK.test(u)) reqs.push(u.split("?")[0]);
  });

  const result = { label, steps: {} };
  await page.goto(base + "/", { waitUntil: "networkidle", timeout: 60000 });
  await page.waitForTimeout(800);
  result.steps.before = await snap(page, reqs);
  reqs.length = 0;

  const reject = page.locator("button.reject");
  const accept = page.locator("button.accept");
  const bannerVisible = await page.locator(".consent").isVisible().catch(() => false);
  result.bannerVisibleOnFirstLoad = bannerVisible;
  result.acceptRejectEqual =
    (await accept.count()) > 0 &&
    (await reject.count()) > 0 &&
    (await accept.isVisible()) &&
    (await reject.isVisible());

  if (bannerVisible && (await reject.count())) {
    await reject.click();
    await page.waitForTimeout(800);
  }
  result.steps.afterReject = await snap(page, reqs);
  reqs.length = 0;

  const settings = page.locator("#cookie-settings");
  result.cookieSettingsPresent = (await settings.count()) > 0;
  if (result.cookieSettingsPresent) {
    await settings.click();
    await page.waitForTimeout(400);
    if (await reject.count()) {
      await reject.click();
      await page.waitForTimeout(800);
    }
  }
  result.steps.afterWithdrawReject = await snap(page, reqs);
  reqs.length = 0;

  if (result.cookieSettingsPresent) {
    await settings.click();
    await page.waitForTimeout(400);
  } else if (await page.locator(".consent").isVisible().catch(() => false)) {
    // already open
  }
  if (await accept.count()) {
    await accept.click();
    await page.waitForTimeout(1500);
  }
  result.steps.afterAccept = await snap(page, reqs);

  await context.close();
  return result;
}

async function runGpc(browser, base, ctx) {
  const context = await browser.newContext({
    locale: ctx.locale,
    timezoneId: ctx.timezoneId,
    extraHTTPHeaders: { "Sec-GPC": "1" },
  });
  await context.addInitScript(() => {
    Object.defineProperty(navigator, "globalPrivacyControl", { get: () => true });
  });
  const page = await context.newPage();
  const reqs = [];
  page.on("request", (r) => {
    const u = r.url();
    if (TRACK.test(u)) reqs.push(u.split("?")[0]);
  });
  await page.goto(base + "/", { waitUntil: "networkidle", timeout: 60000 });
  await page.waitForTimeout(1000);
  const out = {
    label: "GPC",
    bannerHiddenExpected: true,
    bannerVisible: await page.locator(".consent").isVisible().catch(() => false),
    consentValue: await page.evaluate(() => localStorage.getItem("wfb_consent")),
    snap: await snap(page, reqs),
  };
  await context.close();
  return out;
}

function summarize(run) {
  const beforeTrack = run.steps.before.thirdPartyRequests.length;
  const afterRejectTrack = run.steps.afterReject.thirdPartyRequests.length;
  const afterWithdrawTrack = run.steps.afterWithdrawReject.thirdPartyRequests.length;
  return {
    beforeNonessentialCount: beforeTrack,
    afterRejectNonessentialCount: afterRejectTrack,
    afterWithdrawNonessentialCount: afterWithdrawTrack,
    afterAcceptHadTracking: run.steps.afterAccept.thirdPartyRequests.length > 0,
    acceptRejectEqual: run.acceptRejectEqual,
    cookieSettingsPresent: run.cookieSettingsPresent,
  };
}

const report = {
  generatedAt: new Date().toISOString(),
  note: "Real geo-IP cannot be simulated; EEA-like uses de-DE + Europe/Berlin only.",
  targets: {},
};

const browser = await chromium.launch({ headless: true });
for (const t of TARGETS) {
  report.targets[t.name] = { base: t.base, contexts: {} };
  for (const ctx of CONTEXTS) {
    const run = await runScenario(browser, t.base, ctx);
    const gpc = await runGpc(browser, t.base, ctx);
    report.targets[t.name].contexts[ctx.name] = {
      summary: summarize(run),
      gpc: {
        consentValue: gpc.consentValue,
        bannerVisible: gpc.bannerVisible,
        nonessentialCount: gpc.snap.thirdPartyRequests.length,
        requests: gpc.snap.thirdPartyRequests,
      },
      detail: run,
    };
  }
}
await browser.close();

fs.writeFileSync(OUT, JSON.stringify(report, null, 2));
console.log("Wrote", OUT);

// Branch target assertions (local only)
const localUS = report.targets.local.contexts.US.summary;
const localGpc = report.targets.local.contexts.US.gpc;
let fails = 0;
function assert(cond, msg) {
  if (!cond) {
    console.error("FAIL:", msg);
    fails++;
  } else console.log("PASS:", msg);
}
assert(localUS.beforeNonessentialCount === 0, "local US: zero nonessential before consent");
assert(localUS.afterRejectNonessentialCount === 0, "local US: zero nonessential after reject");
assert(localUS.afterWithdrawNonessentialCount === 0, "local US: zero nonessential after withdraw/reject");
assert(localUS.acceptRejectEqual, "local US: Accept and Reject both present");
assert(localUS.cookieSettingsPresent, "local US: Cookie settings link present");
assert(localGpc.consentValue === "denied", "local US GPC: consent denied");
assert(localGpc.nonessentialCount === 0, "local US GPC: zero nonessential requests");
assert(localUS.afterAcceptHadTracking, "local US: Accept loads analytics (GA4 and/or CF beacon)");

process.exit(fails ? 1 : 0);
