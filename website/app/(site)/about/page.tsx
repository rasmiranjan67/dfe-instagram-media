import type { Metadata } from "next";
import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import WhyDFE from "@/components/WhyDFE";
import { WaIcon } from "@/components/Icons";
import { faqSchema } from "@/lib/schema";
import { site, waLink } from "@/lib/site";

export const metadata: Metadata = {
  title: { absolute: "About DFE Technology: Discipline, Focus, Execution | Odisha" },
  description: "DFE Technology is an Odisha-based digital agency. DFE stands for Discipline, Focus and Execution: how we build websites, apps, games, ERP and digital marketing for clients in India, the UK and Canada.",
  alternates: { canonical: "about/" },
};
const faqs = [
  { q: "What does DFE stand for in DFE Technology?", a: "DFE stands for Discipline, Focus and Execution. It is the working principle behind every website, app, game, software and marketing project DFE Technology delivers." },
  { q: "Where is DFE Technology based?", a: "DFE Technology is based in Odisha, India, and works with clients across Odisha, India and abroad, including the UK and Canada." },
  { q: "What does DFE Technology do?", a: "DFE Technology builds websites, Android and iOS apps, games, school management systems and business ERP software, and runs digital marketing including SEO, social media and Google and Meta ads." },
];

export default function About() {
  return (
    <>
      <JsonLd data={faqSchema(faqs)} />
      <section className="sp-hero">
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb"><Link href="/">Home</Link><span aria-hidden>/</span><span aria-current="page">About</span></nav>
          <h1>About DFE Technology</h1>
          <p className="answer">DFE Technology is an Odisha-based digital agency. DFE stands for Discipline, Focus and Execution. We build websites, mobile apps, games, school and business software, and run digital marketing for clients in India, the UK and Canada.</p>
        </div>
      </section>
      <section className="band" style={{ paddingTop: 20 }}><div className="wrap"><WhyDFE link={false} /></div></section>
      <section className="band band-alt">
        <div className="wrap split">
          <div>
            <h2>How we work</h2>
            <ul className="ticks">
              <li>Free consultation to understand your business and goal</li>
              <li>Written plan, timeline and fixed quote</li>
              <li>Design first, so you see it before we build</li>
              <li>Build, test on real devices and launch</li>
              <li>Support, SEO and marketing after launch</li>
            </ul>
          </div>
          <div>
            <h2>Talk to us</h2>
            <p className="lede" style={{ margin: "16px 0 24px" }}>WhatsApp or call {site.phone}, or email {site.email}.</p>
            <a className="btn btn-primary" href={waLink("Hi DFE Technology! I'd like to talk about a project.")} target="_blank" rel="noopener"><WaIcon /> Chat on WhatsApp</a>
          </div>
        </div>
      </section>
      <section className="band"><div className="wrap"><div className="head"><h2>Questions about DFE</h2></div><div className="faq">{faqs.map((f) => <details key={f.q}><summary>{f.q}</summary><p>{f.a}</p></details>)}</div></div></section>
    </>
  );
}
