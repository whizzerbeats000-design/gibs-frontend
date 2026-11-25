/** Searchable routes backed by the application's custom router and SEO shells.
 * STATIC_PAGES in the protected catalogue also includes retired destinations;
 * keep those out of search by allowing only routes implemented by the app.
 */
export const ACTIVE_STATIC_PAGE_PATHS = new Set([
  "/programmes",
  "/about",
  "/news-media",
  "/contact",
  "/admissions",
  "/executive-education",
  "/gallery",
  "/concierge",
  "/privacy-policy",
]);
