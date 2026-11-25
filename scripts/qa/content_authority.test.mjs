import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

const read = (path) => fs.readFileSync(new URL(path, import.meta.url), "utf8");

test("all seeded category introductions remain pending until evidence is recorded", () => {
  const source = read("../../src/lib/programme-content.ts");
  const start = source.indexOf("export const CATEGORY_INTRO_CONTENT");
  const end = source.indexOf("/**\n * Look up a category introduction", start);
  assert.ok(start >= 0 && end > start, "category intro block is present");
  const block = source.slice(start, end);
  const statuses = [...block.matchAll(/status:\s*"([^"]+)"/g)].map((match) => match[1]);
  assert.equal(statuses.length, 15, "all 15 catalogue categories have a record");
  assert.ok(statuses.every((status) => status === "pending-verification"), "no category is approved without recorded evidence");
  assert.doesNotMatch(block, /academic board; verified category curriculum brief/i);
});

test("React and SEO generation enforce the same approved-only publication gate", () => {
  const content = read("../../src/lib/programme-content.ts");
  const react = read("../../src/pages/Programmes.tsx");
  const seo = read("../../scripts/seo-gen.mjs");
  assert.match(content, /c\.status === "approved"/);
  assert.match(react, /approvedCategoryIntro\(/);
  assert.match(seo, /catIntroRec\.status === 'approved'/);
});

test("static generation writes only build output and keeps canonical domain", () => {
  const seo = read("../../scripts/seo-gen.mjs");
  assert.match(seo, /const CANONICAL_DOMAIN = 'https:\/\/gibs\.com\.ng'/);
  assert.doesNotMatch(seo, /writeFileSync\(path\.join\(publicDir/);
  assert.doesNotMatch(seo, /const publicDir = path\.resolve\('public'\)/);
});

test("AI-discovery source copies are identical and avoid unsupported accreditation claims", () => {
  const root = read("../../public/llms.txt");
  const wellKnown = read("../../public/.well-known/llms.txt");
  assert.equal(root, wellKnown);
  assert.match(root, /Corporate registration:/);
  assert.doesNotMatch(root, /Technical Partner|Accredited by CMD|ITF Certificate of Compliance|NSTIF\)/i);
  assert.match(root, /pending curriculum and approval verification/i);
});

test("location page no longer presents claimed facility figures as independently verified", () => {
  const source = read("../../src/pages/LocationDetail.tsx");
  assert.match(source, /CAMPUS_LOCATIONS\.find/);
  assert.doesNotMatch(source, /Accredited by Centre for Management Development/);
  assert.doesNotMatch(source, /Verified Capacity|Verified images/);
  assert.match(source, /confirm current venue availability/);
});

test("public copy does not turn CAC registration into educational accreditation", () => {
  const hero = read("../../src/sections/Hero.tsx");
  const foreign = read("../../src/pages/ExecutiveEducation.tsx");
  const admissions = read("../../src/pages/Admissions.tsx");
  assert.doesNotMatch(hero, /Accredited Executive Education/i);
  assert.doesNotMatch(foreign, /CMD accredited|accredited certification/i);
  assert.match(admissions, /What recognition supports GIBS programmes/);
  assert.match(admissions, /Corporate registration is not educational accreditation/);
});

test("search indexes only active static routes and excludes retired catalogue references", () => {
  const registry = read("../../src/lib/activeStaticRoutes.ts");
  const search = read("../../src/components/Search.tsx");
  const app = read("../../src/App.tsx");
  const seo = read("../../scripts/seo-gen.mjs");
  const paths = [...registry.matchAll(/"(\/[a-z-]+)"/g)].map((match) => match[1]);
  assert.equal(paths.length, 9);
  assert.match(search, /ACTIVE_STATIC_PAGE_PATHS\.has\(p\.to\)/);
  assert.match(search, /MEDIA_COVERAGE\.path/);
  assert.doesNotMatch(search, /\/faculty|\/research-insights|\/events|\/campus/);
  for (const route of paths) {
    assert.ok(app.includes(`case "${route}"`), `${route} is handled by the custom router`);
    assert.ok(
      route === "/news-media"
        ? seo.includes("path: MEDIA_COVERAGE.path")
        : seo.includes(`path: '${route}'`),
      `${route} has an SEO shell route`
    );
  }
});
