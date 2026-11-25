import { expect, test } from "@playwright/test";

test.describe("News & Media", () => {
  test("publishes the Leadership coverage with original-source attribution", async ({ page }) => {
    await page.goto("/news-media");
    await expect(page.getByRole("heading", { level: 2, name: "GIBS Trains Federal Ministry of Justice Staff on Public Service Rules" })).toBeVisible();
    await expect(page.getByText("Leadership Newspaper").first()).toBeVisible();
    await expect(page.getByText("November 2026").first()).toBeVisible();
    const original = page.getByRole("link", { name: "Read Original Publication" }).first();
    await expect(original).toHaveAttribute("href", "https://leadership.ng/gib-school-trains-justice-ministry-staff-on-public-service-rules/");
    await expect(original).toHaveAttribute("target", "_blank");
    await expect(original).toHaveAttribute("rel", "noopener noreferrer");
  });

  test("homepage feature links to News & Media and Leadership Newspaper", async ({ page }) => {
    await page.goto("/");
    await expect(page.getByText("GIBS in the News", { exact: true })).toBeVisible();
    await expect(page.getByRole("link", { name: "View News & Media" })).toHaveAttribute("href", "#/news-media");
    await expect(page.getByRole("link", { name: "Read Original Publication" }).first()).toHaveAttribute("target", "_blank");
  });
});
