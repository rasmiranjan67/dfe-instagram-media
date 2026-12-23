import type { Metadata } from "next";
import Link from "next/link";
import BookCall from "@/components/BookCall";
import JsonLd from "@/components/JsonLd";
import { faqSchema } from "@/lib/schema";
import { site, waLink } from "@/lib/site";

export const metadata: Metadata = {
  title: { absolute: "Book a Free 20-Minute Call | DFE Technology, Odisha" },
  description: "Book a free 20-minute call with DFE Technology about your website, app, digital marketing or school software. Pick a day and time; we call you back.",
  alternates: { canonical: "book-a-call/" },
};
const faqs = [
  { q: "Is the call really free?", a: "Yes. The 20-minute call is free with no obligation. We listen to your goal, suggest what will work and, if you want, send a fixed quote afterwards." },
  { q: "What happens after I book?", a: "Your booking reaches the DFE Technology team straight away. We confirm the exact time on WhatsApp and call you on the number you gave." },
  { q: "Can I talk right now instead?", a: `Yes. Call or WhatsApp ${site.phone}.` },
];

export default function BookACall() {
  return (
    <>
      <JsonLd data={faqSchema(faqs)} />
      <section className="sp-hero">
        <div className="wrap book-grid">
          <div>
            <nav className="crumbs" aria-label="Breadcrumb"><Link href="/">Home</Link><span aria-hidden>/</span><span aria-current="page">Book a call</span></nav>
            <h1>Book a free 20‑minute call</h1>
            <p className="answer">Tell us when suits you. We&apos;ll call, understand your business and suggest the right website, app or marketing plan, with a fixed quote if you want one.</p>
            <ul className="ticks">
              <li>Talk to the team that does the work</li>
              <li>Clear advice in plain language</li>
              <li>Written fixed quote after the call</li>
            </ul>
            <p className="book-alt">Prefer to talk now? Call <a href={`tel:${site.phone.replace(/\s/g, "")}`}>{site.phone}</a> or <a href={waLink("Hi DFE Technology! I'd like to talk about a project.")} target="_blank" rel="noopener">WhatsApp us</a>.</p>
          </div>
          <div className="book-card"><BookCall /></div>
        </div>
      </section>
      <section className="band">
        <div className="wrap"><div className="head"><h2>Questions about the call</h2></div>
          <div className="faq">{faqs.map((f) => <details key={f.q}><summary>{f.q}</summary><p>{f.a}</p></details>)}</div>
        </div>
      </section>
    </>
  );
}
