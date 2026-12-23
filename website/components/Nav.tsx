"use client";
import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { services, site, waLink } from "@/lib/site";
import { serviceIcon, IconPhone } from "./Icons";

const bp = process.env.NEXT_PUBLIC_BASE_PATH || "";

const tel = `tel:${site.phone.replace(/\s/g, "")}`;

export default function Nav() {
  const [scrolled, setScrolled] = useState(false);
  const [mega, setMega] = useState(false);
  const [menu, setMenu] = useState(false);
  const megaRef = useRef<HTMLLIElement>(null);
  useEffect(() => {
    const on = () => setScrolled(window.scrollY > 20);
    on(); window.addEventListener("scroll", on, { passive: true });
    const close = (e: MouseEvent) => { if (megaRef.current && !megaRef.current.contains(e.target as Node)) setMega(false); };
    const esc = (e: KeyboardEvent) => { if (e.key === "Escape") { setMega(false); setMenu(false); } };
    document.addEventListener("click", close); document.addEventListener("keydown", esc);
    return () => { window.removeEventListener("scroll", on); document.removeEventListener("click", close); document.removeEventListener("keydown", esc); };
  }, []);
  return (
    <div className="site-top">
    <div className="topbar">
      <div className="wrap">
        <Link className="promo" href="/free-seo-check/">Is your website losing customers? <b>Get your free SEO score</b></Link>
        <a className="call" href={tel} aria-label={`Call or WhatsApp DFE Technology on ${site.phone}`}><IconPhone /> Call / WhatsApp <span>{site.phone}</span></a>
      </div>
    </div>
    <header className={`nav${scrolled || menu ? " scrolled" : ""}`}>
      <div className="wrap">
        <Link href="/" className="logo" aria-label="DFE Technology home"><img src={`${bp}/logo.png`} alt="DFE Technology" width={107} height={40} /></Link>
        <nav aria-label="Main">
          <ul>
            <li ref={megaRef} style={{ position: "relative" }}>
              <button className="link" aria-expanded={mega} aria-controls="mega" onClick={() => setMega(!mega)}>
                Services <span aria-hidden>▾</span>
              </button>
              {mega && (
                <div className="mega" id="mega">
                  {services.map((s) => { const I = serviceIcon[s.slug]; return (
                    <Link key={s.slug} href={`/services/${s.slug}/`} onClick={() => setMega(false)}>
                      <span className="ic"><I /></span>
                      <span><b>{s.name}</b><span>{s.intro.split(".")[0]}.</span></span>
                    </Link>); })}
                </div>
              )}
            </li>
            <li><Link className="link" href="/free-seo-check/">Free SEO check</Link></li>
            <li><Link className="link" href="/our-work/">Our work</Link></li>
            <li><Link className="link" href="/pricing/">Pricing</Link></li>
            <li><Link className="link" href="/blog/">Blog</Link></li>
            <li><Link className="link" href="/about/">About</Link></li>
            <li><Link className="btn btn-accent" href="/book-a-call/">Book a call</Link></li>
            <li><a className="btn phone-pill" href={tel}><IconPhone /> {site.phone}</a></li>
          </ul>
        </nav>
        <button className="burger" aria-label="Open menu" aria-expanded={menu} onClick={() => setMenu(!menu)}>
          <svg width="22" height="22" viewBox="0 0 24 24" stroke="currentColor" strokeWidth="2" fill="none">{menu ? <path d="M6 6l12 12M18 6L6 18" /> : <path d="M4 7h16M4 12h16M4 17h16" />}</svg>
        </button>
      </div>
      <div className={`mobile-menu${menu ? " open" : ""}`}>
        {services.map((s) => <Link key={s.slug} href={`/services/${s.slug}/`} onClick={() => setMenu(false)}>{s.name}</Link>)}
        <Link href="/free-seo-check/" onClick={() => setMenu(false)}>Free SEO check</Link>
        <Link href="/odisha/" onClick={() => setMenu(false)}>Odisha cities</Link>
        <Link href="/our-work/" onClick={() => setMenu(false)}>Our work</Link>
        <Link href="/pricing/" onClick={() => setMenu(false)}>Pricing</Link>
        <Link href="/case-studies/" onClick={() => setMenu(false)}>Case studies</Link>
        <Link href="/blog/" onClick={() => setMenu(false)}>Blog</Link>
        <Link href="/about/" onClick={() => setMenu(false)}>About</Link>
        <Link className="btn btn-accent" href="/book-a-call/" onClick={() => setMenu(false)}>Book a free call</Link>
        <a className="btn btn-primary" href={tel}><IconPhone /> Call {site.phone}</a>
        <a className="btn btn-line" href={waLink("Hi DFE Technology! I'd like to talk about a project.")} target="_blank" rel="noopener">Chat on WhatsApp</a>
      </div>
    </header>
    </div>
  );
}
