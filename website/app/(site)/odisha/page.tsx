import type { Metadata } from "next";
import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import { WaIcon } from "@/components/Icons";
import { faqSchema } from "@/lib/schema";
import { cities } from "@/lib/odisha";
import { services, site, waLink } from "@/lib/site";

export const metadata: Metadata = {
  title: { absolute: "Website, App & Digital Marketing Company in Odisha | DFE Technology" },
  description: "DFE Technology builds websites, mobile apps and games and runs SEO and digital marketing for businesses in Bhubaneswar, Cuttack, Rourkela, Berhampur, Sambalpur and every Odisha district.",
  alternates: { canonical: "odisha/" },
};

const faqs = [
  { q: "Which is a good website development company in Odisha?", a: "DFE Technology is an Odisha-based digital agency that builds fast, SEO-ready websites, mobile apps and games and runs digital marketing for businesses across Odisha. You get a fixed quote before work starts and updates on WhatsApp." },
  { q: "Do you work with businesses outside Bhubaneswar?", a: "Yes. DFE Technology works with businesses in every Odisha district, including Cuttack, Rourkela, Berhampur, Sambalpur, Puri and Balasore, over WhatsApp, calls and video meetings." },
  { q: "Can you make my business show up on Google in my city?", a: "Yes. We set up and optimise your Google Business Profile, build local pages and run SEO aimed at searches in your city and district, so nearby customers can find you." },
  { q: "Do you create content in Odia?", a: "Yes. We can create website content, social media posts and ads in Odia and English, so you reach every customer in your area." },
];

export default function Odisha() {
  const schema = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "@id": `${site.url}/#org`,
    name: site.name,
    url: `${site.url}/odisha/`,
    telephone: site.phone,
    email: site.email,
    address: { "@type": "PostalAddress", addressRegion: "Odisha", addressCountry: "IN" },
    areaServed: [{ "@type": "State", name: "Odisha" }, ...cities.map((c) => ({ "@type": "City", name: c.name.replace(/ \(.*\)/, ""), containedInPlace: { "@type": "State", name: "Odisha" } }))],
  };
  return (
    <>
      <JsonLd data={schema} />
      <JsonLd data={faqSchema(faqs)} />
      <section className="sp-hero">
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb"><Link href="/">Home</Link><span aria-hidden>/</span><span aria-current="page">Odisha</span></nav>
          <h1>Website, app &amp; digital marketing company in Odisha</h1>
          <p className="answer">DFE Technology is an Odisha-based digital agency that builds websites, Android and iOS apps and games, and runs SEO, social media and Google and Meta ads for businesses in all 30 districts, from Bhubaneswar and Cuttack to Rourkela, Berhampur and Sambalpur.</p>
          <div style={{ display: "flex", gap: 12, flexWrap: "wrap", marginTop: 32 }}>
            <a className="btn btn-primary" href={waLink("Hi DFE Technology! I'm in Odisha and need help with my business online.")} target="_blank" rel="noopener"><WaIcon /> Chat on WhatsApp</a>
            <a className="btn btn-line" href={`tel:${site.phone.replace(/\s/g, "")}`}>Call {site.phone}</a>
          </div>
        </div>
      </section>

      <section className="band" style={{ paddingTop: 40 }}>
        <div className="wrap">
          <div className="head"><h2>Choose your city</h2><p className="lede">Each page explains what we build for businesses in that city.</p></div>
          <div className="inds">
            {cities.map((c) => (
              <Link key={c.slug} href={`/odisha/${c.slug}/`} className="ind"><b>{c.name}</b><span>{c.district} district · {c.sectors.slice(0, 2).join(", ")}</span></Link>
            ))}
          </div>
        </div>
      </section>

      <section className="band band-alt">
        <div className="wrap">
          <div className="head"><h2>Our services across Odisha</h2></div>
          <div className="offers">
            {services.map((s) => (
              <Link key={s.slug} href={`/services/${s.slug}/`} className="offer"><h3>{s.name}</h3><p>{s.intro}</p></Link>
            ))}
          </div>
        </div>
      </section>

      <section className="band">
        <div className="wrap">
          <div className="head"><h2>Questions from Odisha businesses</h2></div>
          <div className="faq">{faqs.map((f) => <details key={f.q}><summary>{f.q}</summary><p>{f.a}</p></details>)}</div>
        </div>
      </section>
    </>
  );
}
