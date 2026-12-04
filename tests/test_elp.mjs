import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const Engine = require("../elp-check/elp-engine.js");
const data = JSON.parse(fs.readFileSync(path.resolve("./elp-check/data/weighpass-elp-data.json"), "utf-8"));

assert.equal(data.questions.length, 5, "Expected 5 60-second ELP stages");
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
assert.ok(sharePa.includes("5/5") && sharePa.includes("weighpass-site/elp-check/"));

const inv = Engine.buildInvoiceData({
  companyName: "Sierra Freight LLC",
  usdot: "3891021",
  driverName: "Carlos Mendez",
  planType: "fleet10",
  dateStr: "2026-12-04",
});
assert.equal(inv.amount, "$199.00 USD");
assert.ok(inv.invoiceNumber.startsWith("WP-20261204-"));

console.log("PASS: Verified WeighPass 5-language ELP check, scoring engine, share text, and compliance invoice builder.");
