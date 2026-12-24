"use client";
import { useEffect, useRef } from "react";
import Link from "next/link";

const bp = process.env.NEXT_PUBLIC_BASE_PATH || "";
const reels = [
  { f: "client-nozentra", t: "“We got you” brand reel", k: "Reference · Nozentra" },
  { f: "client-wdn", t: "Need more customers online?", k: "Reference · WDN" },
  { f: "client-grocery-app", t: "Grocery app launch reel", k: "Reference · Grocery app ad" },
  { f: "client-social-media", t: "Social media management promo", k: "Reference · Agency promo" },
  { f: "reel-slow-website", t: "Boss level: slow website", k: "DFE · Game-style reel" },
  { f: "reel-ai-shopping", t: "POV: an AI shopping bot checks your site", k: "DFE · Trend reel" },
  { f: "reel-video-game", t: "Your business is a video game", k: "DFE · Story reel" },
  { f: "reel-simple-app", t: "“Just a simple app” speedrun", k: "DFE · Humour reel" },
];
const posters = [
  { f: "client-alvixo", t: "Marketing is an investment", k: "Reference · Alvixo" },
  { f: "client-trivx", t: "Lifts your brand up", k: "Reference · Trivx Solutions" },
  { f: "client-ipxpress", t: "Grocery billboard ad", k: "Reference · ipXpress" },
  { f: "client-cart-and-carry", t: "Everything at your door", k: "Reference · Cart and Carry" },
  { f: "client-ready-to-change", t: "UI/UX project creative", k: "Reference · Ready to Change" },
  { f: "poster-cuttack-shop", t: "Get your Cuttack shop online", k: "DFE · Ad poster" },
  { f: "poster-bhubaneswar", t: "Can Bhubaneswar find your business?", k: "DFE · Ad poster" },
  { f: "poster-losing-customers", t: "Is your website losing customers?", k: "DFE · Carousel" },
];

function Reel({ f, t, k }: { f: string; t: string; k: string }) {
  const v = useRef<HTMLVideoElement>(null);
  useEffect(() => {
    const el = v.current; if (!el) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) { el.controls = true; return; }
    // Autoplays (muted) as soon as the reel comes near the screen; pauses when it scrolls away to save data.
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { el.preload = "auto"; el.play().catch(() => {}); } else el.pause(); }, { threshold: 0.15, rootMargin: "200px 0px" });
    io.observe(el); return () => io.disconnect();
  }, []);
  return (
    <figure className="mk-reel">
      <video ref={v} src={`${bp}/showcase/${f}.mp4`} poster={`${bp}/showcase/${f}.jpg`} autoPlay muted loop playsInline preload="none" aria-label={t} width={540} height={960} />
      <figcaption><span>{k}</span>{t}</figcaption>
    </figure>
  );
}

export default function MarketingShowcase() {
  return (
    <>
      <div className="mk-reels">{reels.map((r) => <Reel key={r.f} {...r} />)}</div>
      <div className="mk-posters">
        {posters.map((p) => (
          <figure className="mk-poster" key={p.f}>
            <img src={`${bp}/showcase/${p.f}.jpg`} alt={`${p.k}: ${p.t}`} width={640} height={800} loading="lazy" decoding="async" />
            <figcaption><span>{p.k}</span>{p.t}</figcaption>
          </figure>
        ))}
      </div>
      <div className="mk-foot">
        <p>Our own reels and posters for @dfe_technology, plus reference styles we can create for your brand, every week.</p>
        <p className="mk-note">Note: items marked “Reference” are sample designs collected from Pinterest for inspiration. They were created by the brands shown, not by DFE Technology. Items marked “DFE” are our own work.</p>
        <div className="mk-ctas">
          <Link className="btn btn-primary" href="/services/digital-marketing/">See digital marketing plans</Link>
          <a className="text-link" href="https://www.instagram.com/dfe_technology/" target="_blank" rel="noopener">Follow @dfe_technology</a>
        </div>
      </div>
    </>
  );
}
