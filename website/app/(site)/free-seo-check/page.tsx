import type { Metadata } from "next";
import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import ScoreChecker from "@/components/ScoreChecker";
import { faqSchema } from "@/lib/schema";
import { site } from "@/lib/site";

export const metadata: Metadata = {
  title: { absolute: "Free Website SEO Checker & Instagram Profile Score | DFE Technology" },
  description: "Check your website's SEO, speed and mobile score in 30 seconds, and score your Instagram profile. Free tools by DFE Technology, Odisha.",
  alternates: { canonical: "free-seo-check/" },
};
const faqs = [
  { q: "How do I check my website's SEO score for free?", a: "Enter your website address in DFE Technology's free SEO checker. It scans your site on mobile with Google PageSpeed Insights and shows your SEO, speed, accessibility and best-practice scores with the checks you pass and fail." },
  { q: "How can I check if my Instagram profile is optimised?", a: "Answer 14 quick questions in the Instagram profile checker about your bio, name field, highlights, posting and reels. You get a score out of 100 and a list of what to fix first." },
  { q: "Is the SEO checker really free?", a: "Yes. The checker is free and needs no sign-up. If you want help fixing the issues, DFE Technology can send a free fix plan on WhatsApp." },
];

export default function FreeCheck() {
  const app = { "@context": "https://schema.org", "@type": "WebApplication", name: "Free Website SEO & Instagram Profile Checker", url: `${site.url}/free-seo-check/`, applicationCategory: "BusinessApplication", operatingSystem: "Any", offers: { "@type": "Offer", price: 0, priceCurrency: "INR" }, provider: { "@id": `${site.url}/#org` } };
  return (
    <>
      <JsonLd data={app} />
      <JsonLd data={faqSchema(faqs)} />
      <section className="sp-hero" style={{ paddingBottom: 30 }}>
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb"><Link href="/">Home</Link><span aria-hidden>/</span><span aria-current="page">Free SEO check</span></nav>
          <h1>Check your website and Instagram score, free</h1>
          <p className="answer">See how your website scores on Google SEO, speed and mobile in about 30 seconds, and how well your Instagram profile is set up to win customers. No sign-up needed.</p>
        </div>
      </section>
      <section className="band" style={{ paddingTop: 10 }}><div className="wrap"><ScoreChecker /></div></section>
      <section className="band band-alt"><div className="wrap"><div className="head"><h2>Questions</h2></div><div className="faq">{faqs.map((f) => <details key={f.q}><summary>{f.q}</summary><p>{f.a}</p></details>)}</div></div></section>
    </>
  );
}
