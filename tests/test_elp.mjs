import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const Engine = require("../elp-check/elp-engine.js");
const data = JSON.parse(fs.readFileSync(path.resolve("./elp-check/data/weighpass-elp-data.json"), "utf-8"));

const DOMAIN = "https://weighpass.krisfun.com";

assert.equal(data.questions.length, 5, "Expected 5 60-second ELP stages");
assert.equal(data.stations.length, 20, "Expected all 20 US weigh stations exported");
assert.equal(Engine.LANGUAGES.length, 5, "Expected 5 supported languages");

for (const lang of ["en", "es", "pa", "ru", "zh"]) {
  const strings = Engine.getStrings(lang);
  assert.ok(strings.heroTitle && strings.whatsappBtn, `Missing UI translations for ${lang}`);
  for (const q of data.questions) {
    assert.ok(q.coaching[lang], `Missing coaching translation in ${lang} for ${q.id}`);
  }
}

// Verify scoring logic: 5/5 -> pass, 3/5 -> border, 1/5 -> fail
const allRight = {};
const threeRight = {};
const oneRight = {};
data.questions.forEach((q, idx) => {
  const rightOpt = q.options.find((o) => o.correct).id;
  const wrongOpt = q.options.find((o) => !o.correct).id;
  allRight[q.id] = rightOpt;
  threeRight[q.id] = idx < 3 ? rightOpt : wrongOpt;
  oneRight[q.id] = idx === 0 ? rightOpt : wrongOpt;
});

assert.equal(Engine.scoreQuiz(data.questions, allRight).verdictKey, "pass");
assert.equal(Engine.scoreQuiz(data.questions, threeRight).verdictKey, "border");
assert.equal(Engine.scoreQuiz(data.questions, oneRight).verdictKey, "fail");

const sharePa = Engine.buildShareText("pa", Engine.scoreQuiz(data.questions, allRight));
assert.ok(sharePa.includes("5/5") && sharePa.includes("weighpass.krisfun.com/elp-check/pa/"));
const shareEn = Engine.buildShareText("en", Engine.scoreQuiz(data.questions, allRight));
assert.ok(shareEn.includes("weighpass.krisfun.com/elp-check/"));

const inv = Engine.buildInvoiceData({
  companyName: "Sierra Freight LLC",
  usdot: "3891021",
  driverName: "Carlos Mendez",
  planType: "fleet10",
  dateStr: "2026-12-04",
});
assert.equal(inv.amount, "$199.00 USD");
assert.ok(inv.invoiceNumber.startsWith("WP-20261204-"));

// SEO & Custom Domain Checks
assert.equal(fs.readFileSync("./CNAME", "utf-8").trim(), "weighpass.krisfun.com", "CNAME must match weighpass.krisfun.com");
assert.ok(fs.statSync("./og-card.png").size > 10240, "og-card.png must exist and exceed 10KB");

const analyticsJs = fs.readFileSync("./analytics.js", "utf-8");
assert.ok(
  analyticsJs.includes("phc_sQ9ZP54aKp37shWTNJ26vcsKjBcSPPLEsF6V3TqevxXc") && analyticsJs.includes('app_id: "weighpass"'),
  "analytics.js must include PostHog token and weighpass app_id"
);

const robots = fs.readFileSync("./robots.txt", "utf-8");
assert.ok(robots.includes(`${DOMAIN}/sitemap.xml`), "robots.txt must reference weighpass.krisfun.com sitemap");

const llms = fs.readFileSync("./llms.txt", "utf-8");
assert.ok(llms.includes(`${DOMAIN}/elp-check/`), "llms.txt must reference custom domain");

const keyFile = fs.readFileSync("./4f8b2d6e1a9c4b7d8e3f5a2c6b9d1e4f.txt", "utf-8").trim();
assert.equal(keyFile, "4f8b2d6e1a9c4b7d8e3f5a2c6b9d1e4f");

const sitemap = fs.readFileSync("./sitemap.xml", "utf-8");
assert.ok(sitemap.includes("xhtml:link"), "sitemap.xml must contain xhtml:link hreflang alternates");
const locs = Array.from(sitemap.matchAll(/<loc>([^<]+)<\/loc>/g), (m) => m[1]);
assert.equal(locs.length, 9, "sitemap.xml must contain 9 canonical URLs");

for (const u of locs) {
  assert.ok(u.startsWith(`${DOMAIN}/`), `Sitemap URL must use custom domain: ${u}`);
  assert.ok(!u.includes("github.io"), `Sitemap must not contain github.io: ${u}`);
  const rel = u.slice(DOMAIN.length + 1);
  const diskPath = rel.endsWith(".html") ? path.resolve("./", rel) : path.resolve("./", rel, "index.html");
  assert.ok(fs.existsSync(diskPath), `Missing file for sitemap URL: ${diskPath}`);
  const htmlText = fs.readFileSync(diskPath, "utf-8");
  assert.ok(!htmlText.includes("kawhi-z.github.io"), `Stale github.io URL found in ${diskPath}`);
  assert.ok(
    htmlText.includes(`<link rel="canonical" href="${u}" />`) || htmlText.includes(`<link rel="canonical" href="${u}">`),
    `Missing canonical in ${diskPath}`
  );
  assert.ok(htmlText.includes("analytics.js"), `Missing analytics.js script tag in ${diskPath}`);
}

// Verify all 5 multilingual ELP check pages have pre-rendered static <h1> and complete 6-hreflang cluster
for (const sub of ["", "es/", "pa/", "ru/", "zh/"]) {
  const htmlText = fs.readFileSync(path.resolve("./elp-check", sub, "index.html"), "utf-8");
  assert.match(htmlText, /<h1 id="heroTitle">[^<]+<\/h1>/, `Static h1 must be non-empty in elp-check/${sub}index.html`);
  assert.ok(!htmlText.includes("Stripe Link activating"), `Stale checkout placeholder found in elp-check/${sub}index.html`);
  for (const hlang of ["en", "es", "pa", "ru", "zh-Hans", "x-default"]) {
    assert.ok(htmlText.includes(`hreflang="${hlang}"`), `Missing hreflang=${hlang} in elp-check/${sub}index.html`);
  }
}

console.log("PASS: Verified WeighPass 5-language ELP check, scoring engine, share text, invoice builder, and 9 canonical SEO pages.");
