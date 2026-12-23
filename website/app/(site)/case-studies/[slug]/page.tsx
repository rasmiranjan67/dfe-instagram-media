import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import JsonLd from "@/components/JsonLd";
import { ClientLogo } from "@/components/OurWork";
import { WaIcon } from "@/components/Icons";
import { caseStudies, getCase } from "@/lib/casestudies";
import { services, site, waLink } from "@/lib/site";

export const dynamicParams = false;
export function generateStaticParams() { return caseStudies.map((c) => ({ slug: c.slug })); }
export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const c = getCase((await params).slug); if (!c) return {};
  return { title: { absolute: `${c.name} Case Study: ${c.delivered.slice(0, 2).join(" & ")} | DFE Technology` }, description: c.summary, alternates: { canonical: `case-studies/${c.slug}/` } };
}

export default async function CasePage({ params }: { params: Promise<{ slug: string }> }) {
  const c = getCase((await params).slug); if (!c) notFound();
  const svc = services.filter((s) => c.services.includes(s.slug));
  const others = caseStudies.filter((x) => x.slug !== c.slug).slice(0, 3);
  const schema = { "@context": "https://schema.org", "@type": "Article", headline: `${c.name} case study`, description: c.summary, about: { "@type": "Organization", name: c.name, ...(c.url ? { url: c.url } : {}) }, author: { "@id": `${site.url}/#org`, "@type": "Organization", name: site.name }, mainEntityOfPage: `${site.url}/case-studies/${c.slug}/` };
  return (
    <>
      <JsonLd data={schema} />
      <section className="sp-hero">
        <div className="wrap" style={{ maxWidth: 960 }}>
          <nav className="crumbs" aria-label="Breadcrumb"><Link href="/">Home</Link><span aria-hidden>/</span><Link href="/case-studies/">Case studies</Link><span aria-hidden>/</span><span aria-current="page">{c.name}</span></nav>
          <div style={{ maxWidth: 280 }}><ClientLogo k={c.key} name={c.name} /></div>
          <h1 style={{ marginTop: 20 }}>{c.name}</h1>
          <p className="lede" style={{ marginTop: 10 }}>{c.industry} · {c.location}</p>
          <p className="answer">{c.summary}</p>
          {c.url && <p style={{ marginTop: 24 }}><a className="btn btn-line" href={c.url} target="_blank" rel="noopener">Visit the live site</a></p>}
        </div>
      </section>
      <section className="band" style={{ paddingTop: 20 }}>
        <div className="wrap split" style={{ maxWidth: 960 }}>
          <div><h2>What they needed</h2><p className="lede" style={{ marginTop: 16 }}>{c.need}</p>
            <h3 style={{ marginTop: 36 }}>What we delivered</h3><ul className="ticks">{c.delivered.map((d) => <li key={d}>{d}</li>)}</ul></div>
          <div><h2>Key features</h2><ul className="ticks">{c.features.map((f) => <li key={f}>{f}</li>)}</ul>
            {c.outcome && <><h3 style={{ marginTop: 36 }}>Outcome</h3><p className="lede">{c.outcome}</p></>}</div>
        </div>
      </section>
      <section className="band band-alt">
        <div className="wrap" style={{ maxWidth: 960 }}>
          <h2>Want something similar?</h2>
          <p className="lede" style={{ margin: "14px 0 24px" }}>See the services behind this project or message us for a fixed quote.</p>
          <div style={{ display: "flex", gap: 12, flexWrap: "wrap" }}>
            <a className="btn btn-primary" href={waLink(`Hi DFE Technology! I saw the ${c.name} case study and want something similar.`)} target="_blank" rel="noopener"><WaIcon /> Chat on WhatsApp</a>
            {svc.map((s) => <Link key={s.slug} className="btn btn-line" href={`/services/${s.slug}/`}>{s.name}</Link>)}
            <Link className="btn btn-line" href="/pricing/">See prices</Link>
          </div>
          <h3 style={{ marginTop: 48, marginBottom: 14 }}>More case studies</h3>
          <div className="direct">{others.map((o) => <Link key={o.slug} href={`/case-studies/${o.slug}/`}><span><small>{o.industry}</small><b>{o.name}</b></span></Link>)}</div>
        </div>
      </section>
    </>
  );
}
