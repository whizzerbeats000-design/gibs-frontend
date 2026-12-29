import { PageHero } from "../components/PageHero";
import { BtnLink, ClosingQuiet } from "../components/ui";
import { ProgrammeCard, DIRECTORY_GRID } from "../components/cards";
import { Reveal } from "../components/motion";
import { ArrowUpRight } from "../components/icons";
import { Link } from "../lib/router";
import { useSeo } from "../lib/router";
import { PROGRAMMES } from "../lib/data";
import { findScheduleRanges } from "../lib/scheduleDates.mjs";

const FOREIGN_HUBS = [
  {
    city: "Kigali (Rwanda)",
    destination: "Kigali",
    coursesCount: 8,
    fee: "$4,800 USD",
    summary: "East Africa regional hub for service quality, ICT literacy, business process management, ethics, customer relationship, and regulatory compliance.",
  },
  {
    city: "Dubai (UAE)",
    destination: "Dubai",
    coursesCount: 5,
    fee: "$4,800 USD",
    summary: "Middle East innovation hub for administrative management, secretarial techniques, utilities regulation, leadership innovation, and interpersonal skills.",
  },
  {
    city: "London (UK)",
    destination: "London",
    coursesCount: 4,
    fee: "£4,800 GBP",
    summary: "European executive hub for top utility regulators, telecom executives, ICT security awareness, and knowledge management.",
  },
  {
    city: "Houston, Texas (USA)",
    destination: "Houston",
    coursesCount: 5,
    fee: "$5,000 – $9,500 USD",
    summary: "North American technology & energy hub for smart cities, Big Data, AI/5G, knowledge management, and utilities regulatory management (1–2 week options).",
  },
];

function scheduleWindow(destination: string) {
  const ranges = PROGRAMMES
    .filter((programme) => programme.destination === destination)
    .flatMap((programme) => findScheduleRanges(programme.schedule, 2027));
  if (!ranges.length) return "Contact GIBS for confirmed dates";
  const first = new Date(Math.min(...ranges.map((range) => range.start.getTime())));
  const last = new Date(Math.max(...ranges.map((range) => range.end.getTime())));
  const format = (date: Date) => new Intl.DateTimeFormat("en", { month: "long", day: "numeric", timeZone: "UTC" }).format(date);
  return `${format(first)}–${format(last)}, 2027`;
}

export default function ExecutiveEducation() {
  const foreignProgrammes = PROGRAMMES.filter((p) => p.destination !== "Local");

  useSeo({
    title: "2027 Foreign Executive Training | Goshen International Business School",
    description:
      `Browse GIBS's ${foreignProgrammes.length} foreign executive training programmes for 2027 in Kigali, Dubai, London and Houston, plus customized in-plant workshops.`,
  });

  return (
    <>
      <PageHero
        eyebrow="International & Customized Training"
        title="Training abroad and in-plant"
        intro="22 foreign executive programmes run in Kigali, Dubai, London and Houston, alongside in-plant workshops built around your organisation's own systems."
        breadcrumbs={[{ label: "Foreign & Executive Training" }]}
        meta={
          <div className="flex flex-wrap gap-3">
            <BtnLink
              to="/contact?type=Foreign+Training+Programmes+(Kigali,+Dubai,+London,+Houston)"
              variant="gold"
              size="md"
            >
              Make an Enquiry
              <ArrowUpRight className="h-3.5 w-3.5" />
            </BtnLink>
            <BtnLink
              to="/contact?type=Customized+In-Plant+Workshop+Request"
              variant="outline-ink"
              size="md"
            >
              Request In-Plant Workshop
            </BtnLink>
          </div>
        }
      />

      {/* 4 International Hubs Grid */}
      <section className="bg-white section-y">
        <div className="container-x grid lg:grid-cols-12">
          <div className="lg:col-span-5">
            <Reveal>
              <p className="eyebrow">4 International Destinations</p>
              <h2 className="type-h2 mt-4 text-ink">
                Foreign Executive Training <em className="italic text-forest-700">Hubs.</em>
              </h2>
              <p className="mt-3 max-w-prose type-body">

              </p>
            </Reveal>
          </div>

          <div className="mt-12 grid gap-8 sm:grid-cols-2 lg:col-span-7 lg:mt-0">
            {FOREIGN_HUBS.map((hub) => (
              <div key={hub.city} className="flex flex-col rounded-panel border border-line bg-paper p-7 shadow-crisp">
                <span className="pill pill-forest self-start">
                  {hub.coursesCount} Programmes
                </span>
                <h3 className="card-title mt-4 text-ink">{hub.city}</h3>
                <p className="mt-1 text-sm font-bold text-forest-700">Fee: {hub.fee}</p>
                <p className="text-xs font-medium text-muted">Schedule window: {scheduleWindow(hub.destination)}</p>
                <p className="mt-4 flex-1 text-sm leading-relaxed text-ink/80 max-w-prose">{hub.summary}</p>
                <div className="mt-6 border-t rule pt-4">
                  <Link
                    to="/programmes"
                    className="inline-flex min-h-[44px] items-center gap-1 text-[13px] font-bold text-forest-700 hover:text-forest-900 focus-visible:outline-2 focus-visible:outline-forest-600 focus-visible:outline-offset-2 rounded-xs"
                  >
                    View courses
                    <ArrowUpRight className="h-3.5 w-3.5" />
                  </Link>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* In-Plant Customized Workshops */}
      <section className="border-y border-line bg-forest-900 section-y text-ivory">
        <div className="container-x grid lg:grid-cols-12">
          <div className="lg:col-span-7">
            <Reveal>
              <p className="eyebrow-light">Customized In-Plant Delivery</p>
              <h2 className="type-h2 mt-4">
                Bring GIBS training and curriculum directly to your organisation
              </h2>
              <p className="mt-6 text-sm leading-relaxed text-ivory/85 max-w-prose">
                GIBS designs and delivers customized in-plant workshops for government ministries,
                departments, agencies, and private corporate bodies. Courses can be tailored to
                address your specific operating challenges, scheduled at your preferred venue and dates.
              </p>
              <div className="mt-8 flex flex-wrap gap-4">
                <BtnLink
                  to="/contact?type=Customized+In-Plant+Workshop+Request"
                  variant="gold"
                  size="lg"
                  className="w-full sm:w-auto"
                >
                  Request In-Plant Proposal
                  <ArrowUpRight className="h-4 w-4" />
                </BtnLink>
                <BtnLink to="/contact" variant="outline-light" size="lg" className="w-full sm:w-auto">
                  Speak with Registry
                </BtnLink>
              </div>
            </Reveal>
          </div>

          <div className="lg:col-span-5">
            <div className="rounded-panel border border-ivory/20 bg-forest-950/70 p-7 shadow-lift max-w-editorial">
              <p className="eyebrow-light">In-Plant Advantages</p>
              <ul className="mt-5 space-y-4 text-sm text-ivory/85">
                <li className="flex items-start gap-3">
                  <span className="font-mono text-xs font-semibold text-forest-300">01</span>
                  <span>Cost-effective team training at your institutional facility</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="font-mono text-xs font-semibold text-forest-300">02</span>
                  <span>Curriculum customized to internal SOPs, systems, and challenges</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="font-mono text-xs font-semibold text-forest-300">03</span>
                  <span>Flexible scheduling aligned with organizational calendars</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="font-mono text-xs font-semibold text-forest-300">04</span>
                  <span>GIBS-issued certificates of completion for participants</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      {/* Training methodology */}
      <section className="border-y border-line bg-white section-y">
        <div className="container-x grid gap-10 lg:grid-cols-12">
          <div className="lg:col-span-4">
            <Reveal>
              <h2 className="type-h2 text-ink">METHODOLOGY:</h2>
            </Reveal>
          </div>
          <div className="lg:col-span-8">
            <Reveal>
              <p className="max-w-prose text-[15px] leading-relaxed text-ink/85">
                &quot;Our scheme of training provides and involves high potential personnel with conceptual framework. Learning techniques such as discussion, syndicate session, lecture, audio-visual and training aids, case study, conference methods, simulation, and Role play are mostly employed in our training sessions. In these situations, the learning process is designed to directly address the title of the training within the context of professional areas of our participants. We have the critical capabilities to help you succeed in this ever changing global business environment with our world-class training facilities.&quot;
              </p>
            </Reveal>
          </div>
        </div>
      </section>

      {/* All 22 Foreign Programmes List */}
      <section className="bg-white section-y">
        <div className="container-x">
          <div className="flex flex-wrap items-end justify-between gap-4 border-b rule pb-6">
            <div>
              <p className="eyebrow">2027 Overseas Calendar</p>
              <h2 className="type-h2 mt-2 text-ink">
                All 22 Foreign Training Programmes
              </h2>
            </div>
            <p className="meta">{foreignProgrammes.length} International Courses</p>
          </div>

          <div className={"mt-6 border-t rule pt-6 " + DIRECTORY_GRID}>
            {foreignProgrammes.map((p) => (
              <div key={p.id}>
                <ProgrammeCard programme={p} />
              </div>
            ))}
          </div>
        </div>
      </section>

      <ClosingQuiet
        eyebrow="Overseas Training"
        title="Training outside Nigeria"
        body="Our international desk can issue visa support letters, confirm itineraries, and process enrolments for the Kigali, Houston, London, Dubai and other executive training hubs."
        actions={
          <>
            <BtnLink
              to="/contact?type=Foreign+Training+Programmes+(Kigali,+Dubai,+London,+Houston)"
              variant="gold"
              size="lg"
              className="w-full sm:w-auto"
            >
              Make an Enquiry
            </BtnLink>
            <BtnLink to="/concierge" variant="outline-ink" size="lg" className="w-full sm:w-auto">
              Ask GIBS AI
            </BtnLink>
          </>
        }
      />
    </>
  );
}
