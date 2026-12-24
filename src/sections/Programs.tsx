import { Reveal } from "../components/motion";
import { BtnLink, Eyebrow } from "../components/ui";
import { ArrowUpRight } from "../components/icons";
import { Link } from "../lib/router";
import {
  PROGRAMMES,
  LOCAL_PROGRAMMES,
  FOREIGN_PROGRAMMES,
  HOME_PROGRAMME_BANDS,
  type Programme,
} from "../lib/data";

/* Keep the three authored local highlight bands. The old foreign band points
 * at positional catalogue records, which now resolve mostly to local courses.
 * Foreign highlights instead come from the existing runtime catalogue, one
 * record for each destination, so destination grouping cannot drift with array
 * ordering and no programme facts are duplicated here. */
const LOCAL_BAND_SLUGS = HOME_PROGRAMME_BANDS
  .filter((band) => band.band !== "Foreign Executive Training Hubs")
  .flatMap((band) => band.slugs);

const SELECTED_LOCAL_PROGRAMMES = LOCAL_BAND_SLUGS
  .map((slug) => PROGRAMMES.find((p) => p.slug === slug))
  .filter((p): p is Programme => Boolean(p))
  .filter((p) => p.destination === "Local");

const SELECTED_FOREIGN_PROGRAMMES = [
  ...new Set(FOREIGN_PROGRAMMES.map((programme) => programme.destination)),
]
  .map((destination) =>
    FOREIGN_PROGRAMMES.find((programme) => programme.destination === destination)
  )
  .filter((p): p is Programme => Boolean(p));

const PROGRAMME_GROUPS = [
  {
    title: "Local Programmes",
    body: `${LOCAL_PROGRAMMES.length} programmes across Nigeria, with training locations including Ilorin, Abuja and Ibafo.`,
    cta: "View Local Programmes",
    to: "/programmes",
    selected: SELECTED_LOCAL_PROGRAMMES,
  },
  {
    title: "Foreign Executive Programmes",
    body: `${FOREIGN_PROGRAMMES.length} international executive programmes across Kigali, Dubai, London and Houston.`,
    cta: "View Foreign Executive Programmes",
    to: "/executive-education",
    selected: SELECTED_FOREIGN_PROGRAMMES,
  },
];

/** One row of the editorial list: real title, destination where applicable, detail link.
    Sized to scan rather than to describe — the catalogue carries the copy. */
function ProgrammeListItem({ programme }: { programme: Programme }) {
  const isForeign = programme.destination !== "Local";
  return (
    <li className="border-t border-line/70">
      <Link to={`/programmes/${programme.slug}`} className="group flex items-start justify-between gap-3 py-3.5 sm:py-4">
        <span className="min-w-0">
          <span className="card-title block wrap-anywhere group-hover:text-forest-800 group-focus-visible:text-forest-700 transition-colors">
            {programme.title}
          </span>
          <span className="meta mt-1 block min-h-[1.5em]">
            {isForeign ? `${programme.destination} Hub` : null}
          </span>
        </span>
        <ArrowUpRight className="mt-1 h-4 w-4 shrink-0 text-forest-600 transition-transform duration-200 group-hover:-translate-y-0.5 group-hover:translate-x-0.5 group-focus-visible:-translate-y-0.5 group-focus-visible:translate-x-0.5" />
      </Link>
    </li>
  );
}

export default function ProgrammeDiscovery() {
  return (
    <section id="programmes" className="relative bg-white border-b border-line/60">
      <div className="container-x mx-auto section-y text-left">
        <div className="grid gap-8 lg:grid-cols-12 lg:gap-10">
          <div className="lg:col-span-5">
            <Reveal>
              <Eyebrow>Programme Discovery</Eyebrow>
            </Reveal>
            <Reveal delay={0.08} y={28}>
              <h2 className="type-h2 mt-5 text-ink">
                2027 Programme Catalogue
              </h2>
            </Reveal>
          </div>
          <Reveal delay={0.16} className="lg:col-span-6 lg:col-start-7">
            <p className="max-w-prose type-body">
              Professional development programmes in Nigeria and international
              executive training.
            </p>
          </Reveal>
        </div>

        <div className="mt-14 space-y-12 sm:mt-16 sm:space-y-14">
          {PROGRAMME_GROUPS.map((group) => (
            <Reveal key={group.title} delay={0.08}>
              <h3 className="type-h3 text-forest-600">{group.title}</h3>
              <p className="mt-3 max-w-prose type-body text-muted">{group.body}</p>

              <ul className="mt-8 grid gap-x-12 sm:grid-cols-2">
                {group.selected.map((programme) => (
                  <ProgrammeListItem key={programme.slug} programme={programme} />
                ))}
              </ul>

              {/* Long label on the foreign CTA would overrun 320px, so it wraps
                  to a full-width pill on phones and returns to auto-width from
                  sm up. */}
              <div className="mt-8">
                <BtnLink
                  to={group.to}
                  variant="primary"
                  size="lg"
                  className="w-full justify-center whitespace-normal px-5 text-center text-sm sm:w-auto sm:whitespace-nowrap sm:px-7"
                >
                  {group.cta}
                  <ArrowUpRight className="h-4 w-4" />
                </BtnLink>
              </div>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}
