import Link from "next/link";
import ContactForm from "@/components/ContactForm";
import AuditForm from "@/components/AuditForm";
import JsonLd from "@/components/JsonLd";
import { WaIcon, IconMail, IconPhone, IconInsta, serviceIcon } from "@/components/Icons";
import { faqSchema } from "@/lib/schema";
import { homeFaqs, services, site, waLink } from "@/lib/site";
import { cities } from "@/lib/odisha";
import OurWork, { ClientLogo } from "@/components/OurWork";
import { clients } from "@/lib/work";
import { caseStudies } from "@/lib/casestudies";
import MarketingShowcase from "@/components/MarketingShowcase";
import WhyDFE from "@/components/WhyDFE";
import ScoreChecker from "@/components/ScoreChecker";
import AiEra from "@/components/AiEra";
import PopularSearches from "@/components/PopularSearches";

const pains = [
  { t: "Nobody finds you on Google", d: "Customers search for what you sell and find your competitors instead." },
  { t: "Your website doesn't bring enquiries", d: "Slow, outdated or hard to use on a phone, so visitors leave without contacting you." },
  { t: "Social media without results", d: "Posting regularly but likes aren't turning into customers or sales." },
  { t: "Too many vendors", d: "One person for the website, another for the app, another for ads. Nothing connects." },
];
const industries = [
  { b: "Retail & shops", s: "Online stores, catalogues and local SEO" },
  { b: "Restaurants & cafés", s: "Ordering apps, menus and reels" },
  { b: "Clinics & healthcare", s: "Booking websites and Google visibility" },
  { b: "Education & coaching", s: "Course sites, learning apps and games" },
  { b: "Real estate", s: "Property listings and lead campaigns" },
  { b: "Startups", s: "MVP apps, launch sites and growth" },
  { b: "Fitness & salons", s: "Booking apps and social content" },
  { b: "Brands & D2C", s: "E-commerce, ads and branded games" },
];
const journey = [
  { t: "Chat", d: "Tell us your goal on WhatsApp or a call. We ask the right questions." },
  { t: "Plan & quote", d: "A clear plan, timeline and fixed price before work starts." },
  { t: "Design", d: "See screens and give feedback before anything is built." },
  { t: "Build & launch", d: "We develop, test on real devices and go live." },
  { t: "Grow", d: "Marketing, SEO and updates so it keeps bringing customers." },
];
const featured = ["pvm", "gb", "trucks99", "broadway", "silvara", "ossrc"];

export default function Home() {
  return (
    <>
      <JsonLd data={faqSchema(homeFaqs)} />
      <section className="hero">
        <div className="wrap hero-grid">
          <div>
            <span className="eyebrow rise">DFE Technology · Website, app &amp; marketing agency · Odisha, India</span>
            <h1 className="rise"><span className="soft">Websites, apps and marketing for</span> businesses ready to grow.</h1>
            <p className="lede rise"><Link href="/services/website-development/">Websites</Link>, <Link href="/services/app-development/">mobile apps</Link>, school and business software, <Link href="/services/game-development/">games</Link> and <Link href="/services/digital-marketing/">digital marketing</Link> for schools, traders, dealers and brands in Odisha, the UK and Canada. DFE Technology means one accountable team, a written quote, and work you fully own.</p>
            <div className="ctas rise">
              <Link className="btn btn-primary" href="/book-a-call/">Book a free 20-minute call</Link>
              <Link className="text-link" href="/our-work/">Or see our work</Link>
            </div>
            <p className="proof rise">Same-day reply · Fixed price before we start</p>
          </div>
          <aside className="hero-side" aria-label="DFE Technology at a glance">
            <div className="hstat"><b>140+</b><span>Websites delivered for schools, traders, dealers, realtors and non-profits</span></div>
            <div className="hstat"><b>3</b><span>Countries served: India, UK and Canada</span></div>
            <div className="hstat"><b>2</b><span>Of our own apps live on Google Play</span></div>
            <Link className="hero-card" href="/free-seo-check/"><small>Free tool</small><b>What does Google think of your website?</b><span>SEO, speed and mobile score in 30 seconds.</span></Link>
          </aside>
        </div>
      </section>

      <section className="featured" aria-labelledby="feat-h">
        <div className="wrap">
          <div className="featured-head"><h2 id="feat-h">Featured work</h2><Link className="text-link" href="/case-studies/">All case studies</Link></div>
          <div className="feat-row">
            {featured.map((k) => { const c = clients.find((x) => x.key === k)!; const cs = caseStudies.find((x) => x.key === k); return (
              <Link className="feat" key={k} href={cs ? `/case-studies/${cs.slug}/` : "/our-work/"}>
                <ClientLogo k={k} name={c.name} />
                <b>{c.name}</b><span>{c.work.split(/,| and /)[0]}</span>
              </Link>); })}
          </div>
        </div>
      </section>

      <section className="band" id="services">
        <div className="wrap">
          <div className="head"><span className="eyebrow">What we do</span><h2>Everything your business needs online, from one team.</h2><p className="lede">Design, development and marketing working together, so every part pushes the same goal: more customers.</p></div>
          <div className="bento">
            {services.map((s) => (
              <Link className="svc" key={s.slug} href={`/services/${s.slug}/`}>
                <div><span className="kicker">{s.short}</span><h3>{s.h1}</h3></div>
                <div><p>{s.intro}</p><ul>{s.offers.slice(0, 4).map((o) => <li key={o.title}>{o.title}</li>)}</ul></div>
                <span className="more" aria-hidden><i>→</i></span>
              </Link>))}
          </div>
        </div>
      </section>

      <section className="band band-alt" id="marketing-work">
        <div className="wrap">
          <div className="head"><span className="eyebrow">Digital marketing work</span><h2>Reels and posters people stop scrolling for.</h2><p className="lede">Short reels, ad posters and app launch creatives: our own work, plus reference styles we can create for your brand to stop the scroll and bring enquiries.</p></div>
          <MarketingShowcase />
        </div>
      </section>

      <section className="band" id="why">
        <div className="wrap"><WhyDFE /></div>
      </section>

      <section className="band band-alt">
        <div className="wrap">
          <div className="head"><span className="eyebrow">Sound familiar?</span><h2>Struggling to get customers online?</h2><p className="lede">Most businesses we talk to are stuck on at least one of these.</p></div>
          <div className="pains">{pains.map((p) => <div className="pain" key={p.t}><h3>{p.t}</h3><p>{p.d}</p></div>)}</div>
          <div className="fix"><p>One team that builds it, ranks it and markets it. That&apos;s DFE.</p><Link className="btn btn-primary" href="#contact">Fix it with DFE</Link></div>
        </div>
      </section>

      <section className="band">
        <div className="wrap">
          <div className="head"><h2>Built for businesses like yours.</h2><p className="lede">From neighbourhood shops to funded startups, we tailor the plan to how your customers buy.</p></div>
          <div className="inds">{industries.map((x) => <div className="ind" key={x.b}><b>{x.b}</b><span>{x.s}</span></div>)}</div>
        </div>
      </section>

      <section className="band band-alt">
        <div className="wrap">
          <div className="head"><h2>Serving businesses across Odisha.</h2><p className="lede">From Bhubaneswar and Cuttack to Rourkela, Berhampur and Sambalpur, we help businesses in every district get found and get customers.</p></div>
          <div className="chips">{cities.map((c) => <Link key={c.slug} className="chip" href={`/odisha/${c.slug}/`}><span>{c.name.replace(/ \(.*\)/, "")}</span></Link>)}</div>
          <p style={{ marginTop: 18 }}><Link className="btn btn-line" href="/odisha/">See all Odisha locations</Link></p>
        </div>
      </section>

      <section className="band" id="work">
        <div className="wrap">
          <OurWork />
          <p style={{ marginTop: 20 }}><Link className="btn btn-line" href="/our-work/">See our work</Link></p>
        </div>
      </section>

      <section className="band band-alt" id="process">
        <div className="wrap">
          <div className="head"><h2>From first message to more customers.</h2><p className="lede">No jargon and no surprise bills. You always know what happens next.</p></div>
          <ol className="journey" style={{ listStyle: "none" }}>{journey.map((j, i) => <li className="step" key={j.t}><div className="n">{i + 1}</div><h3>{j.t}</h3><p>{j.d}</p></li>)}</ol>
        </div>
      </section>

      <section className="band" id="ai-era">
        <div className="wrap"><AiEra /></div>
      </section>

      <section className="band band-alt" id="score">
        <div className="wrap">
          <div className="head"><h2>How does your business score online?</h2><p className="lede">Free tools: check your website's Google SEO and speed, and your Instagram profile, in under a minute.</p></div>
          <ScoreChecker />
        </div>
      </section>

      <section className="band" id="audit">
        <div className="wrap">
          <div className="audit">
            <div>
              <h2>Get a free website audit.</h2>
              <p className="lede" style={{ marginTop: 12 }}>Send your website and we&apos;ll tell you, in plain language, what&apos;s stopping it from bringing customers.</p>
              <ul><li>Speed on mobile</li><li>Google visibility and SEO basics</li><li>How easy it is to contact you</li><li>Design and trust fixes to make first</li></ul>
            </div>
            <AuditForm />
          </div>
        </div>
      </section>

      <section className="band band-alt" id="faq">
        <div className="wrap">
          <div className="head"><span className="eyebrow">FAQ</span><h2>Questions people ask us.</h2></div>
          <div className="faq">{homeFaqs.map((f) => <details key={f.q}><summary>{f.q}</summary><p>{f.a}</p></details>)}</div>
        </div>
      </section>

      <section className="band" id="searches">
        <div className="wrap"><PopularSearches /></div>
      </section>

      <section className="band band-alt" id="contact">
        <div className="wrap contact">
          <div>
            <h2>Let&apos;s build something your customers love.</h2>
            <p className="lede" style={{ marginTop: 12 }}>Takes 30 seconds. Your details go straight to our WhatsApp, and we reply with ideas and a quote.</p>
            <div className="direct">
              <a href={waLink("Hi DFE Technology!")} target="_blank" rel="noopener"><span className="ic"><WaIcon /></span><span><small>WhatsApp</small><b>Chat with the team</b></span></a>
              <a href={`tel:${site.phone.replace(/\s/g, "")}`}><span className="ic"><IconPhone /></span><span><small>Call</small><b>{site.phone}</b></span></a>
              <a href={`mailto:${site.email}`}><span className="ic"><IconMail /></span><span><small>Email</small><b>{site.email}</b></span></a>
              <a href={site.instagram} target="_blank" rel="noopener"><span className="ic"><IconInsta /></span><span><small>Instagram</small><b>@dfe_technology</b></span></a>
            </div>
          </div>
          <div className="card"><ContactForm /></div>
        </div>
      </section>
    </>
  );
}
