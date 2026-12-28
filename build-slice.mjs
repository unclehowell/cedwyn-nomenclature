#!/usr/bin/env node
/* Build this webapp's slice of the central catalogue.
   Usage: node build-slice.mjs <lexicon.json> <central-catalogue.json> <out slice.json>

   The slice holds, in full:
   - every concept and wording this webapp shows (its own register), and
   - every central catalogue record those wordings cite (EV-#### ids
     found anywhere in a wording's fields), copied whole, not as pointers.
   Each record carries its central id and a SHA-256 fingerprint of its
   canonical form, so sync can compare fingerprints and re-pull only
   what changed, and so the union of all webapp slices can rebuild the
   centre if the centre is ever lost. Records cited but missing from
   the centre are listed by id under "missingFromCentre" — never
   silently dropped. */
import { readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";

const [lexPath, centrePath, outPath] = process.argv.slice(2);
if (!lexPath || !centrePath || !outPath) {
  console.error("usage: node build-slice.mjs <lexicon.json> <central-catalogue.json> <out>");
  process.exit(2);
}
const lexicon = JSON.parse(readFileSync(lexPath, "utf8"));
const centreRaw = JSON.parse(readFileSync(centrePath, "utf8"));
const centre = Array.isArray(centreRaw)
  ? centreRaw
  : centreRaw.records || centreRaw.items || centreRaw.entries || [];

const canonical = (v) =>
  Array.isArray(v)
    ? "[" + v.map(canonical).join(",") + "]"
    : v && typeof v === "object"
      ? "{" + Object.keys(v).sort().map((k) => JSON.stringify(k) + ":" + canonical(v[k])).join(",") + "}"
      : JSON.stringify(v);
const fingerprint = (v) => createHash("sha256").update(canonical(v)).digest("hex");

const concepts = Array.isArray(lexicon)
  ? lexicon
  : lexicon.concepts || lexicon.things || lexicon.entries || [];
const cited = new Set();
for (const c of concepts) {
  for (const m of JSON.stringify(c).matchAll(/\bEV-\d{4}\b/g)) cited.add(m[0]);
}
const byId = new Map(centre.map((r) => [r.id || r.uid || r.record_id, r]));
const records = [];
const missing = [];
for (const id of [...cited].sort()) {
  const rec = byId.get(id);
  if (rec) records.push({ centralId: id, fingerprint: fingerprint(rec), record: rec });
  else missing.push(id);
}

const slice = {
  webapp: "nomenclature",
  route: "https://bucklerfamily.estate/nomenclature/",
  mirror: "https://unclehowell.github.io/cedwyn-nomenclature/",
  generated: new Date().toISOString(),
  lexiconVersion: lexicon.version || null,
  lexiconGenerated: lexicon.generated || null,
  selection:
    "Every concept and wording shown by this webapp, plus every central " +
    "catalogue record cited by those wordings, held in full with central " +
    "id and fingerprint. Union of all webapp slices rebuilds the centre's " +
    "cited-record index; uncited central records belong to other slices.",
  counts: {
    concepts: concepts.length,
    citedCatalogueRecords: cited.size,
    heldInFull: records.length,
    missingFromCentre: missing.length,
  },
  concepts,
  catalogueRecords: records,
  missingFromCentre: missing,
};
writeFileSync(outPath, JSON.stringify(slice, null, 1) + "\n");
console.log(
  `slice: ${concepts.length} concepts, ${records.length}/${cited.size} cited ` +
  `catalogue records held in full, ${missing.length} missing from centre`);
