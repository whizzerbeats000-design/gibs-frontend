import { PageHero } from "../components/PageHero";
import { Reveal } from "../components/motion";
import { ArrowTextLink } from "../components/ui";
import { useSeo } from "../lib/router";
import { MEDIA_COVERAGE } from "../lib/mediaCoverage.mjs";

export default function NewsMedia() {
  useSeo({
    title: `${MEDIA_COVERAGE.pageTitle} | Goshen International Business School`,
    description: MEDIA_COVERAGE.pageDescription,
  });

  return (
    <>
      <PageHero
        eyebrow="GIBS / News & Media"
        title="News &"
        italic="Media."
        intro={MEDIA_COVERAGE.pageDescription}
        breadcrumbs={[{ label: "News & Media" }]}
      />

      <section className="paper-grain bg-paper">
        <div className="container-x section-y">
          <article className="mx-auto max-w-editorial border-y border-forest-900/20 py-8 sm:py-10">
            <Reveal>
              <p className="eyebrow text-forest-700">
                {MEDIA_COVERAGE.publication} <span aria-hidden="true">·</span> {MEDIA_COVERAGE.publicationDate}
              </p>
              <h2 className="display-serif mt-5 text-3xl leading-tight tracking-tight text-forest-950 sm:text-4xl lg:text-5xl">
                {MEDIA_COVERAGE.headline}
              </h2>
              <p className="mt-7 max-w-prose type-body leading-relaxed text-ink/85">
                {MEDIA_COVERAGE.summary}
              </p>
              <p className="mt-5 max-w-prose type-body leading-relaxed text-ink/85">
                {MEDIA_COVERAGE.ceoStatement}
              </p>
              <div className="mt-8 flex flex-wrap items-center gap-x-8 gap-y-4 border-t border-forest-900/15 pt-5">
                <a
                  href={MEDIA_COVERAGE.originalUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="btn btn-primary btn-md"
                >
                  Read Original Publication <span aria-hidden="true">↗</span>
                </a>
                <ArrowTextLink to="/about">About GIBS</ArrowTextLink>
              </div>
            </Reveal>
          </article>
        </div>
      </section>
    </>
  );
}
