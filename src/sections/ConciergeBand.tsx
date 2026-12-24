import { Reveal } from "../components/motion";
import { Link } from "../lib/router";
import { ArrowUpRight } from "../components/icons";
import { useConcierge } from "../components/Concierge";

export default function ConciergeBand() {
  const { setOpen } = useConcierge();

  return (
    <section className="relative border-t border-line/60 bg-white">
      <div className="container-x band-y">
        <div className="max-w-4xl min-w-0">
          <Reveal>
            <p className="eyebrow mb-2">Interactive Guide</p>
            <h2 className="type-h2 text-ink">
              The digital
              <br />
              <em className="italic text-forest-700">programme guide.</em>
            </h2>
          </Reveal>
          <Reveal delay={0.12}>
            <p className="mt-5 max-w-xl type-body text-ink/85">
              GIBS AI answers questions directly about the 2027 programme catalogue,
              overseas training hubs, and training locations.
            </p>
          </Reveal>
          <Reveal delay={0.18}>
            <div className="mt-8 flex flex-wrap items-center gap-x-8 gap-y-4">
              <button type="button" onClick={() => setOpen(true)} className="btn btn-primary btn-lg w-full sm:w-auto">
                Open GIBS AI
              </button>
              <Link to="/concierge" className="group link-underline text-sm font-semibold text-forest-700">
                GIBS AI page
                <ArrowUpRight className="h-3.5 w-3.5 transition-transform duration-300 group-hover:-translate-y-0.5 group-hover:translate-x-0.5" />
              </Link>
            </div>
          </Reveal>
        </div>
      </div>
    </section>
  );
}
