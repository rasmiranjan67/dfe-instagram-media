import type { Metadata } from "next";
import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import OurWork from "@/components/OurWork";
import { WaIcon } from "@/components/Icons";
import { products } from "@/lib/work";
import { site, waLink } from "@/lib/site";

export const metadata: Metadata = {
  title: { absolute: "Our Work: Clients, Apps & Games | DFE Technology, Odisha" },
  description: "Clients DFE Technology has built for, including schools, traders and organisations, plus our own products: the Color Clash game, the Bhakti app and a school attendance system with parent notifications.",
  alternates: { canonical: "our-work/" },
};

export default function Work() {
  const schema = {
    "@context": "https://schema.org",
    "@graph": products.filter((p) => p.url).map((p) => ({
      "@type": "SoftwareApplication", name: p.name, operatingSystem: "Android",
      applicationCategory: p.kind.startsWith("Mobile game") ? "GameApplication" : "LifestyleApplication",
      url: p.url, author: { "@id": `${site.url}/#org`, "@type": "Organization", name: site.name },
    })),
  };
  return (
    <>
      {schema["@graph"].length > 0 && <JsonLd data={schema} />}
      <section className="sp-hero">
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb"><Link href="/">Home</Link><span aria-hidden>/</span><span aria-current="page">Our work</span></nav>
          <h1>Our work</h1>
          <p className="answer">DFE Technology has built websites, apps and systems for schools, traders, automotive businesses and organisations, and publishes its own products, including the Color Clash game and the Bhakti app on Google Play.</p>
        </div>
      </section>
      <section className="band" style={{ paddingTop: 30 }}>
        <div className="wrap"><OurWork heading={false} /></div>
      </section>
      <section className="band band-alt">
        <div className="wrap" style={{ textAlign: "center" }}>
          <h2>Want to be next?</h2>
          <p className="lede" style={{ margin: "16px auto 28px" }}>Tell us what you need and get a plan and fixed quote on WhatsApp.</p>
          <a className="btn btn-primary" href={waLink("Hi DFE Technology! I saw your work and want to discuss a project.")} target="_blank" rel="noopener"><WaIcon /> Chat on WhatsApp</a>
        </div>
      </section>
    </>
  );
}
