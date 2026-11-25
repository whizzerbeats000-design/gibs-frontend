import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { MEDIA_COVERAGE } from "../../src/lib/mediaCoverage.mjs";

const distDir = process.env.GIBS_DIST_DIR
  ? resolve(process.cwd(), process.env.GIBS_DIST_DIR)
  : join(process.cwd(), "dist");
const read = (route) => readFileSync(join(distDir, route, "index.html"), "utf8");

test("News & Media static shell matches the shared editorial record", () => {
  const html = read("news-media");
  for (const value of [
    MEDIA_COVERAGE.pageTitle,
    MEDIA_COVERAGE.pageDescription,
    MEDIA_COVERAGE.headline,
    MEDIA_COVERAGE.publication,
    MEDIA_COVERAGE.publicationDate,
    MEDIA_COVERAGE.summary,
    MEDIA_COVERAGE.ceoStatement,
    MEDIA_COVERAGE.originalUrl,
    "Read Original Publication",
  ]) {
    assert.ok(html.includes(value), `static route includes shared value: ${value}`);
  }
  assert.match(html, /target="_blank" rel="noopener noreferrer">Read Original Publication/);
  assert.match(html, /<link rel="canonical" href="https:\/\/gibs\.com\.ng\/news-media"/);
  assert.match(html, /<link rel="modulepreload" href="\/assets\/NewsMedia-[^\"]+\.js">/);
  assert.match(html, /<title>News &amp; Media \| Goshen International Business School<\/title>/);
});

test("homepage news feature uses the same headline, source, date, and summary", () => {
  const html = read("");
  for (const value of [
    MEDIA_COVERAGE.headline,
    MEDIA_COVERAGE.publication,
    MEDIA_COVERAGE.publicationDate,
    MEDIA_COVERAGE.summary,
  ]) assert.ok(html.includes(value), `homepage includes ${value}`);
  assert.match(html, /href="\/news-media"/);
  assert.ok(html.includes(MEDIA_COVERAGE.originalUrl));
});

test("About and AI-discovery output link to the authoritative media route", () => {
  const about = read("about");
  assert.match(about, /href="\/news-media">GIBS in the News &amp; Media/);
  const llms = readFileSync(join(distDir, "llms.txt"), "utf8");
  const wellKnown = readFileSync(join(distDir, ".well-known", "llms.txt"), "utf8");
  assert.equal(llms, wellKnown, "both generated AI-discovery files agree");
  assert.ok(llms.includes(`https://gibs.com.ng${MEDIA_COVERAGE.path}`));
});

test("NewsArticle JSON-LD attributes the source without inventing a publication day or image", () => {
  const html = read("news-media");
  const blocks = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)];
  const schemas = blocks.flatMap(([, value]) => JSON.parse(value));
  const article = schemas.find((schema) => schema["@type"] === "NewsArticle");
  assert.ok(article, "NewsArticle schema exists");
  assert.equal(article.headline, MEDIA_COVERAGE.headline);
  assert.equal(article.sourceOrganization.name, MEDIA_COVERAGE.publication);
  assert.equal(article.isBasedOn, MEDIA_COVERAGE.originalUrl);
  assert.equal(article.url, "https://gibs.com.ng/news-media");
  assert.equal("datePublished" in article, false, "month-level date is not expanded to a fabricated day");
  assert.equal("image" in article, false, "no article image is claimed");
});
