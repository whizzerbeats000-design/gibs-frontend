import { ArrowTextLink } from "../components/ui";
import { Reveal } from "../components/motion";
import { MEDIA_COVERAGE } from "../lib/mediaCoverage.mjs";

export default function NewsInTheNews() {
  return (
    <section className="paper-grain border-y border-line/70 bg-paper">
      <div className="container-x section-y grid gap-10 lg:grid-cols-12 lg:items-end">
        <div className="lg:col-span-4">
          <Reveal>
            <p className="eyebrow">GIBS in the News</p>
            <h2 className="type-h2 mt-4 text-ink">
              Coverage &amp; <em className="italic text-forest-700">reporting.</em>
            </h2>
          </Reveal>
        </div>
        <article className="border-t-2 border-forest-700 pt-5 lg:col-span-8">
          <Reveal delay={0.08}>
            <p className="eyebrow text-forest-700">
              {MEDIA_COVERAGE.publication} <span aria-hidden="true">·</span> {MEDIA_COVERAGE.publicationDate}
            </p>
            <h3 className="display-serif mt-3 max-w-editorial text-2xl leading-tight text-forest-950 sm:text-3xl">
              {MEDIA_COVERAGE.headline}
            </h3>
            <p className="mt-4 max-w-prose type-body text-muted">
              {MEDIA_COVERAGE.summary}
            </p>
            <div className="mt-6 flex flex-wrap items-center gap-x-8 gap-y-4">
              <ArrowTextLink to={MEDIA_COVERAGE.path}>View News &amp; Media</ArrowTextLink>
              <a
                href={MEDIA_COVERAGE.originalUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="link-underline text-sm text-forest-700"
              >
                Read Original Publication <span aria-hidden="true">↗</span>
              </a>
            </div>
          </Reveal>
        </article>
      </div>
    </section>
  );
}
