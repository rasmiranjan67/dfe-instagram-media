import type { Metadata } from "next";
import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import Packages from "@/components/Packages";
import { faqSchema } from "@/lib/schema";
import { extras, groups } from "@/lib/pricing";
import { site, waLink } from "@/lib/site";

export const metadata: Metadata = {
  title: { absolute: "Website, App & Digital Marketing Packages and Prices in Odisha | DFE Technology" },
  description: "Clear prices in Indian rupees: websites from ₹599, apps from ₹49,999, digital marketing from ₹5,999/month and school management systems from ₹24,999. DFE Technology, Odisha.",
  alternates: { canonical: "pricing/" },
};

const faqs = [
  { q: "How much does a website cost with DFE Technology?", a: "A Starter website starts at ₹599 for a one-page site (extra pages ₹999 each), a Business website ₹14,999 and an E-commerce store ₹29,999. Custom web apps start from ₹59,999. Domain and hosting are charged at actual cost." },
  { q: "How much does it cost to build a mobile app?", a: "DFE Technology's App Starter package starts from ₹49,999 for an Android app, the Business App (Android + iOS with admin panel) from ₹99,999, and marketplace or advanced apps from ₹1,99,999. You get a fixed quote after a free requirement call." },
  { q: "What do digital marketing packages cost per month?", a: "Local SEO is ₹5,999/month, Social Starter ₹7,999/month, Growth ₹14,999/month and Performance Pro ₹29,999/month. Ad budgets are paid directly to Meta or Google." },
  { q: "How much is a school management system?", a: "DFE Technology's School Management System starts from ₹24,999 for setup, with yearly support from ₹9,999. It includes attendance with instant parent notifications, fees, exams and reports." },
  { q: "Is GST included?", a: "Prices are shown in Indian rupees. GST is added where applicable, and the final amount is always in your written quote before work starts." },
  { q: "Do you take part payments?", a: "Yes. Projects usually start with an advance and the balance is paid in milestones. Details are agreed in your quote." },
];

export default function Pricing() {
  const offers = {
    "@context": "https://schema.org", "@type": "OfferCatalog", name: "DFE Technology packages", url: `${site.url}/pricing/`,
    itemListElement: groups.flatMap((g) => g.plans.map((p) => ({ "@type": "Offer", name: p.name, price: p.price, priceCurrency: "INR", category: g.title, seller: { "@id": `${site.url}/#org` } }))),
  };
  return (
    <>
      <JsonLd data={offers} />
      <JsonLd data={faqSchema(faqs)} />
      <section className="sp-hero">
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb"><Link href="/">Home</Link><span aria-hidden>/</span><span aria-current="page">Pricing</span></nav>
          <h1>Simple packages, clear prices</h1>
          <p className="answer">DFE Technology's prices in Indian rupees: websites from ₹599, mobile apps from ₹49,999, digital marketing from ₹5,999 a month and school management systems from ₹24,999. Every project gets a written fixed quote before work starts.</p>
          <nav className="pkg-jump" aria-label="Package types">{groups.map((g) => <a key={g.id} href={`#${g.id}`}>{g.title.replace(" packages", "").replace(" (monthly)", "")}</a>)}</nav>
        </div>
      </section>
      <section className="band" style={{ paddingTop: 20 }}>
        <div className="wrap">
          {groups.map((g) => <Packages key={g.id} group={g} />)}
          <div className="pkg-group">
            <div className="pkg-head"><h2>Add-ons</h2></div>
            <div className="extras">{extras.map((e) => <div key={e.name}><span>{e.name}</span><b>{e.price}</b></div>)}</div>
          </div>
        </div>
      </section>
      <section className="band band-alt">
        <div className="wrap">
          <div className="head"><h2>Pricing questions</h2></div>
          <div className="faq">{faqs.map((f) => <details key={f.q}><summary>{f.q}</summary><p>{f.a}</p></details>)}</div>
          <p style={{ marginTop: 32 }}><a className="btn btn-primary" href={waLink("Hi DFE Technology! I'd like a quote.")} target="_blank" rel="noopener">Get a free quote on WhatsApp</a></p>
        </div>
      </section>
    </>
  );
}
