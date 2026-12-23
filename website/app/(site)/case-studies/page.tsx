import type { Metadata } from "next";
import Link from "next/link";
import { caseStudies } from "@/lib/casestudies";
import { ClientLogo } from "@/components/OurWork";

export const metadata: Metadata = {
  title: { absolute: "Case Studies: Websites, Apps, ERP & Marketing | DFE Technology" },
  description: "Real projects by DFE Technology: school management systems, ERP, marketplaces, e-commerce stores, apps and websites for clients in Odisha, India, the UK and Canada.",
  alternates: { canonical: "case-studies/" },
};

export default function Cases() {
  return (
    <>
      <section className="sp-hero">
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb"><Link href="/">Home</Link><span aria-hidden>/</span><span aria-current="page">Case studies</span></nav>
          <h1>Case studies</h1>
          <p className="answer">What DFE Technology built for each client: schools in Odisha, marketplaces, an e-commerce brand, a UK garage business, a Canadian brokerage and more.</p>
        </div>
      </section>
      <section className="band" style={{ paddingTop: 20 }}>
        <div className="wrap clients">
          {caseStudies.map((c) => (
            <Link key={c.slug} href={`/case-studies/${c.slug}/`} className="client">
              <ClientLogo k={c.key} name={c.name} />
              <b>{c.name}</b><span>{c.industry} · {c.location}</span><em>{c.summary}</em><small>Read case study ›</small>
            </Link>
          ))}
        </div>
      </section>
    </>
  );
}
