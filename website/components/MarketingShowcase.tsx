"use client";
import { useEffect, useRef } from "react";
import Link from "next/link";

const bp = process.env.NEXT_PUBLIC_BASE_PATH || "";
const reels = [
  { f: "reel-slow-website", t: "Boss level: slow website", k: "Game-style reel" },
  { f: "reel-ai-shopping", t: "POV: an AI shopping bot checks your site", k: "Trend reel" },
  { f: "reel-video-game", t: "Your business is a video game", k: "Story reel" },
  { f: "reel-simple-app", t: "\u201cJust a simple app\u201d speedrun", k: "Humour reel" },
];
const posters = [
  { f: "poster-cuttack-shop", t: "Get your Cuttack shop online", k: "Ad poster" },
  { f: "poster-bhubaneswar", t: "Can Bhubaneswar find your business?", k: "Ad poster" },
  { f: "poster-losing-customers", t: "Is your website losing customers?", k: "Carousel" },
  { f: "poster-instagram-checklist", t: "Instagram profile checklist", k: "Carousel" },
  { f: "poster-puri-hotel", t: "Puri hotels: more direct bookings", k: "Carousel" },
  { f: "poster-mini-games", t: "Ads get skipped. Games get played.", k: "Carousel" },
];

function Reel({ f, t, k }: { f: string; t: string; k: string }) {
  const v = useRef<HTMLVideoElement>(null);
  useEffect(() => {
    const el = v.current; if (!el) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) { el.controls = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) el.play().catch(() => {}); else el.pause(); }, { threshold: 0.5 });
    io.observe(el); return () => io.disconnect();
  }, []);
  return (
    <figure className="mk-reel">
      <video ref={v} src={`${bp}/showcase/${f}.mp4`} poster={`${bp}/showcase/${f}.jpg`} muted loop playsInline preload="none" aria-label={t} width={540} height={960} />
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
        <p>Every reel and poster here was designed by DFE for our own Instagram. We make the same kind of content for your brand, every week.</p>
        <div className="mk-ctas">
          <Link className="btn btn-primary" href="/services/digital-marketing/">See digital marketing plans</Link>
          <a className="text-link" href="https://www.instagram.com/dfe_technology/" target="_blank" rel="noopener">Follow @dfe_technology</a>
        </div>
      </div>
    </>
  );
}
