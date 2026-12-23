import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import ContactForm from "@/components/ContactForm";
import JsonLd from "@/components/JsonLd";
import { WaIcon } from "@/components/Icons";
import { faqSchema } from "@/lib/schema";
import { cities, getCity } from "@/lib/odisha";
import { getPosts } from "@/lib/posts";
import { services, site, waLink } from "@/lib/site";

export const dynamicParams = false;
export function generateStaticParams() { return cities.map((c) => ({ city: c.slug })); }

const short = (n: string) => n.replace(/ \(.*\)/, "");

export async function generateMetadata({ params }: { params: Promise<{ city: string }> }): Promise<Metadata> {
  const c = getCity((await params).city);
  if (!c) return {};
  const n = short(c.name);
  return {
    title: { absolute: `Website, App & Digital Marketing Company in ${n}, Odisha | DFE Technology` },
    description: `DFE Technology builds websites, mobile apps and games and runs SEO and social media marketing for businesses in ${n}, ${c.district} district, Odisha. Fixed quote on WhatsApp.`,
    keywords: [`website development company in ${n}`, `web designer ${n}`, `app developer ${n}`, `digital marketing agency ${n}`, `SEO ${n}`, `${n} Odisha`],
    alternates: { canonical: `odisha/${c.slug}/` },
    openGraph: { title: `DFE Technology in ${n}, Odisha`, url: `odisha/${c.slug}/`, images: ["og.png"] },
  };
}

export default async function CityPage({ params }: { params: Promise<{ city: string }> }) {
  const c = getCity((await params).city);
  if (!c) notFound();
  const n = short(c.name);
  const faqs = [
    { q: `Which company makes websites in ${n}?`, a: `DFE Technology builds websites, online stores and landing pages for businesses in ${n} and across ${c.district} district. Every site is mobile-first, SEO-ready and comes with WhatsApp enquiry buttons and a fixed quote before work starts.` },
    { q: `How can my ${n} business get more customers online?`, a: `Start with a fast website, an optimised Google Business Profile so you show up on Google Maps in ${n}, and regular Instagram and Facebook posts. Add Google or Meta ads when you want faster results. DFE Technology can handle all of these.` },
    { q: `Do you meet clients in ${n}?`, a: `Most projects run smoothly over WhatsApp, calls and video meetings, which keeps costs down. Message DFE Technology to discuss what works best for your project.` },
    { q: `Do you build mobile apps for businesses in ${n}?`, a: `Yes. DFE Technology builds Android and iOS apps for ${n} businesses, such as booking, ordering, delivery and business management apps, and publishes them on the Play Store and App Store.` },
  ];
  const others = cities.filter((x) => x.slug !== c.slug && (c.nearby.some((nb) => x.name.startsWith(nb)) || x.district === c.district)).slice(0, 4);
  const fill = cities.filter((x) => x.slug !== c.slug && !others.includes(x)).slice(0, 6 - others.length);
  const related = [...others, ...fill];
  const posts = getPosts().slice(0, 3);
  const schema = {
    "@context": "https://schema.org",
    "@graph": [
      { "@type": "ProfessionalService", "@id": `${site.url}/#org`, name: site.name, url: `${site.url}/`, telephone: site.phone, email: site.email,
        image: `${site.url}/og.png`, address: { "@type": "PostalAddress", addressRegion: "Odisha", addressCountry: "IN" },
        areaServed: { "@type": "City", name: n, containedInPlace: { "@type": "AdministrativeArea", name: `${c.district} district, Odisha` } },
        makesOffer: services.map((s) => ({ "@type": "Offer", itemOffered: { "@type": "Service", name: `${s.name} in ${n}`, url: `${site.url}/services/${s.slug}/` } })) },
      { "@type": "BreadcrumbList", itemListElement: [
        { "@type": "ListItem", position: 1, name: "Home", item: `${site.url}/` },
        { "@type": "ListItem", position: 2, name: "Odisha", item: `${site.url}/odisha/` },
        { "@type": "ListItem", position: 3, name: n, item: `${site.url}/odisha/${c.slug}/` } ] },
    ],
  };
  return (
    <>
      <JsonLd data={schema} />
      <JsonLd data={faqSchema(faqs)} />
      <section className="sp-hero">
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb"><Link href="/">Home</Link><span aria-hidden>/</span><Link href="/odisha/">Odisha</Link><span aria-hidden>/</span><span aria-current="page">{n}</span></nav>
          <h1>Website, app &amp; digital marketing company in {n}</h1>
          <p className="answer">DFE Technology builds websites, mobile apps and games and runs SEO, social media and Google and Meta ads for businesses in {n} and across {c.district} district, Odisha. Tell us what you need on WhatsApp and get a plan and a fixed quote, usually the same day.</p>
          <div style={{ display: "flex", gap: 12, flexWrap: "wrap", marginTop: 32 }}>
            <a className="btn btn-primary" href={waLink(`Hi DFE Technology! I'm in ${n} and need help with my business online.`)} target="_blank" rel="noopener"><WaIcon /> WhatsApp {site.phone}</a>
            <Link className="btn btn-line" href="#contact">Get a free quote</Link>
          </div>
        </div>
      </section>

      <section className="band" style={{ paddingTop: 40 }}>
        <div className="wrap split">
          <div>
            <h2>Doing business in {n}</h2>
            <p className="lede" style={{ marginTop: 18 }}>{n} is {c.context.charAt(0).toLowerCase() + c.context.slice(1)}</p>
            <p className="lede" style={{ marginTop: 14 }}>Customers here search on their phones before they call or visit. A fast website, a strong Google Maps listing and active social media decide whether they find you or a competitor.</p>
          </div>
          <div>
            <h3 style={{ marginBottom: 6 }}>Businesses we help in {n}</h3>
            <ul className="ticks">{c.sectors.map((s) => <li key={s}>{s}</li>)}</ul>
          </div>
        </div>
      </section>

      <section className="band band-alt">
        <div className="wrap">
          <div className="head"><h2>Ideas for {n} businesses</h2></div>
          <div className="offers">{c.ideas.map((i) => <article className="offer" key={i.title}><h3>{i.title}</h3><p>{i.text}</p></article>)}</div>
        </div>
      </section>

      <section className="band">
        <div className="wrap">
          <div className="head"><h2>Our services in {n}</h2></div>
          <div className="offers">
            {services.map((s) => (
              <Link key={s.slug} href={`/services/${s.slug}/`} className="offer"><h3>{s.name} in {n}</h3><p>{s.offers.slice(0, 3).map((o) => o.title).join(" · ")}</p></Link>
            ))}
          </div>
          <p className="lede" style={{ marginTop: 28 }}>We also serve nearby areas including {c.nearby.join(", ")}.</p>
        </div>
      </section>

      <section className="band band-alt">
        <div className="wrap">
          <div className="head"><h2>Questions from {n} businesses</h2></div>
          <div className="faq">{faqs.map((f) => <details key={f.q}><summary>{f.q}</summary><p>{f.a}</p></details>)}</div>
        </div>
      </section>

      <section className="band" id="contact">
        <div className="wrap contact">
          <div>
            <h2>Start your project in {n}</h2>
            <p className="lede" style={{ marginTop: 18 }}>Your details go straight to our WhatsApp. Call <a href={`tel:${site.phone.replace(/\s/g, "")}`}>{site.phone}</a> or email <a href={`mailto:${site.email}`}>{site.email}</a>.</p>
            <h3 style={{ marginTop: 40, marginBottom: 14 }}>Other cities in Odisha</h3>
            <div className="direct">{related.map((o) => <Link key={o.slug} href={`/odisha/${o.slug}/`}><span><small>{o.district}</small><b>{short(o.name)}</b></span></Link>)}</div>
            {posts.length > 0 && <>
              <h3 style={{ marginTop: 40, marginBottom: 14 }}>Helpful guides</h3>
              <div className="direct">{posts.map((p) => <Link key={p.slug} href={`/blog/${p.slug}/`}><span><b>{p.title}</b></span></Link>)}</div>
            </>}
          </div>
          <div className="card"><ContactForm /></div>
        </div>
      </section>
    </>
  );
}
