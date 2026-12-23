"use client";
import { useState } from "react";
import { site, waLink } from "@/lib/site";
import { submitLead as saveLead } from "@/lib/leads";
import { WaIcon } from "./Icons";

/* ---------------- shared ---------------- */
const grade = (n: number) => (n >= 90 ? { t: "Excellent", c: "#1F7A45" } : n >= 70 ? { t: "Good", c: "#4E7A12" } : n >= 50 ? { t: "Needs work", c: "#A35F00" } : { t: "Poor", c: "#B4233C" });
function Ring({ value, label, size = 132 }: { value: number; label: string; size?: number }) {
  const r = size / 2 - 10, c = 2 * Math.PI * r, g = grade(value);
  return (
    <div className="ring" style={{ width: size }}>
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`} aria-hidden>
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="rgba(23,18,31,.1)" strokeWidth="10" />
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke={g.c} strokeWidth="10" strokeLinecap="round"
          strokeDasharray={c} strokeDashoffset={c * (1 - value / 100)} transform={`rotate(-90 ${size / 2} ${size / 2})`} style={{ transition: "stroke-dashoffset 1s ease" }} />
      </svg>
      <div className="ring-num"><b>{value}</b><span>{label}</span></div>
    </div>
  );
}
function openWa(text: string) {
  const a = document.createElement("a"); a.href = waLink(text); a.target = "_blank"; a.rel = "noopener";
  document.body.appendChild(a); a.click(); a.remove();
}

/* ---------------- website SEO ---------------- */
type Audit = { id: string; title: string; ok: boolean };
type SeoResult = { url: string; overall: number; seo: number; perf: number; a11y: number; bp: number; seoAudits: Audit[]; perfTips: string[]; lcp?: string };
const PSI_KEY = (site as unknown as { psiKey?: string }).psiKey || "";

function normalise(u: string) {
  let s = u.trim(); if (!s) return "";
  if (!/^https?:\/\//i.test(s)) s = "https://" + s;
  try { const x = new URL(s); if (!x.hostname.includes(".")) return ""; return x.href; } catch { return ""; }
}

function WebsiteChecker() {
  const [url, setUrl] = useState("");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const [res, setRes] = useState<SeoResult | null>(null);
  const [step, setStep] = useState(0);
  const steps = ["Opening your website on a phone…", "Checking Google SEO basics…", "Measuring speed…", "Checking accessibility and security…", "Almost done…"];

  async function run(e: React.FormEvent) {
    e.preventDefault();
    const u = normalise(url);
    if (!u) { setErr("Enter a website address, for example www.yourbusiness.com."); return; }
    setErr(""); setRes(null); setBusy(true); setStep(0);
    const timer = setInterval(() => setStep((s) => Math.min(s + 1, steps.length - 1)), 6000);
    try {
      const q = new URLSearchParams({ url: u, strategy: "mobile" });
      ["seo", "performance", "accessibility", "best-practices"].forEach((c) => q.append("category", c));
      if (PSI_KEY) q.set("key", PSI_KEY);
      const r = await fetch(`https://www.googleapis.com/pagespeedonline/v5/runPagespeed?${q}`);
      const j = await r.json();
      if (!r.ok || !j.lighthouseResult) {
        const m = j?.error?.message || "";
        throw new Error(/quota|rate/i.test(m) ? "Our checker is busy right now. Try again in a minute, or ask us on WhatsApp for a free manual audit." : "We couldn't open that website. Check the address and try again.");
      }
      const L = j.lighthouseResult, cat = L.categories, au = L.audits;
      const sc = (k: string) => Math.round((cat[k]?.score ?? 0) * 100);
      const seo = sc("seo"), perf = sc("performance"), a11y = sc("accessibility"), bp = sc("best-practices");
      const seoAudits: Audit[] = (cat.seo?.auditRefs || [])
        .filter((a: { weight: number; id: string }) => a.weight > 0 && au[a.id] && au[a.id].score !== null)
        .map((a: { id: string }) => ({ id: a.id, title: au[a.id].title, ok: au[a.id].score === 1 }));
      const perfTips: string[] = Object.values(au as Record<string, { details?: { type?: string }; score: number | null; title: string }>)
        .filter((a) => a.details?.type === "opportunity" && a.score !== null && a.score < 0.9).slice(0, 4).map((a) => a.title);
      const overall = Math.round(seo * 0.35 + perf * 0.35 + a11y * 0.15 + bp * 0.15);
      setRes({ url: u, overall, seo, perf, a11y, bp, seoAudits, perfTips, lcp: au["largest-contentful-paint"]?.displayValue });
    } catch (e2) {
      setErr((e2 as Error).message || "Something went wrong. Please try again.");
    } finally { clearInterval(timer); setBusy(false); }
  }

  function getPlan() {
    if (!res) return;
    const fails = res.seoAudits.filter((a) => !a.ok).map((a) => a.title);
    const msg = `Hi DFE Technology! I checked my website on your SEO checker.\nWebsite: ${res.url}\nOverall score: ${res.overall}/100 (SEO ${res.seo}, Speed ${res.perf}, Accessibility ${res.a11y}, Best practices ${res.bp})${fails.length ? "\nIssues: " + fails.slice(0, 5).join("; ") : ""}\nPlease send me the free fix plan.`;
    openWa(msg);
    saveLead({ source: "audit", name: "SEO checker visitor", website: res.url, message: `Website score ${res.overall}/100 · SEO ${res.seo} · Speed ${res.perf} · A11y ${res.a11y} · BP ${res.bp}`, page: location.pathname });
  }

  return (
    <div>
      <form className="chk-form" onSubmit={run} noValidate>
        <label htmlFor="chk-url" className="sr">Website address</label>
        <input id="chk-url" className="inp" inputMode="url" placeholder="www.yourbusiness.com" value={url} onChange={(e) => setUrl(e.target.value)} disabled={busy} />
        <button className="btn btn-primary" disabled={busy}>{busy ? "Checking…" : "Check my website"}</button>
      </form>
      {err && <p className="err" role="alert" style={{ marginTop: 10 }}>{err}</p>}
      {busy && <div className="chk-wait" role="status"><span className="spin" />{steps[step]} <small>This takes 20–40 seconds.</small></div>}
      {res && (
        <div className="chk-result">
          <div className="chk-rings">
            <div className="chk-main"><Ring value={res.overall} label="Overall" size={168} /><p style={{ color: grade(res.overall).c, fontWeight: 800 }}>{grade(res.overall).t}</p></div>
            <div className="chk-sub"><Ring value={res.seo} label="SEO" size={108} /><Ring value={res.perf} label="Speed" size={108} /><Ring value={res.a11y} label="Accessibility" size={108} /><Ring value={res.bp} label="Best practices" size={108} /></div>
          </div>
          <p className="chk-note">Scanned on mobile by Google PageSpeed Insights{res.lcp ? ` · main content loads in ${res.lcp}` : ""}.</p>
          <div className="chk-cols">
            <div>
              <h3>Google SEO checks</h3>
              <ul className="chk-list">{res.seoAudits.map((a) => <li key={a.id} className={a.ok ? "ok" : "bad"}><span aria-label={a.ok ? "Pass" : "Fail"}>{a.ok ? "✓" : "✕"}</span>{a.title}</li>)}</ul>
            </div>
            <div>
              <h3>What's slowing it down</h3>
              {res.perfTips.length ? <ul className="chk-list">{res.perfTips.map((t) => <li key={t} className="bad"><span>!</span>{t}</li>)}</ul> : <p className="lede">No major speed problems found.</p>}
              <div className="chk-cta">
                <b>Want these fixed?</b>
                <p>Get a free fix plan from DFE Technology on WhatsApp, with what to fix first and what it costs.</p>
                <button className="btn btn-primary" onClick={getPlan}><WaIcon /> Get my free fix plan</button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

/* ---------------- Instagram profile ---------------- */
const IG_Q = [
  { q: "Is it a Business or Creator account?", tip: "Switch to a Professional account to unlock contact buttons, insights and ads.", w: 8 },
  { q: "Is your profile photo your logo, clear even when small?", tip: "Use a simple logo on a plain background so it's readable at tiny sizes.", w: 6 },
  { q: "Does your Name field include what you do and your city? (e.g. \"DFE | Web Design Bhubaneswar\")", tip: "Instagram search reads the Name field. Add your main service and city.", w: 9 },
  { q: "Does your bio say what you do, for whom, and where?", tip: "Write one line each: what you offer, who it's for, your city or area.", w: 8 },
  { q: "Does your bio have a clear call to action? (e.g. \"WhatsApp for a free quote\")", tip: "Tell visitors exactly what to do next.", w: 7 },
  { q: "Is there a link in bio to your website or WhatsApp?", tip: "Add your website or a WhatsApp link so interest turns into enquiries.", w: 8 },
  { q: "Are Call / Email / WhatsApp contact buttons turned on?", tip: "Edit profile → Contact options, and add phone, email and WhatsApp.", w: 7 },
  { q: "Do you have Story Highlights for services, work, reviews and contact?", tip: "Create 4–6 highlights with branded covers. They work like a mini website.", w: 7 },
  { q: "Do you post at least 3 times a week?", tip: "Consistency matters more than perfection. Plan a weekly content calendar.", w: 8 },
  { q: "Do you post at least 2 Reels a week?", tip: "Reels reach people who don't follow you yet. Aim for 2–4 a week.", w: 9 },
  { q: "Do your posts use consistent brand colours and templates?", tip: "A consistent look builds trust and makes your posts recognisable.", w: 5 },
  { q: "Have you pinned your best work or offer to the top?", tip: "Pin up to 3 posts: best work, a client review and your offer.", w: 5 },
  { q: "Do you reply to comments and DMs within 24 hours?", tip: "Fast replies turn followers into customers and help reach.", w: 7 },
  { q: "Do you use location tags and local hashtags?", tip: "Tag your city and use local hashtags (e.g. #bhubaneswar #odishabusiness).", w: 6 },
];
type Ans = 0 | 0.5 | 1;

function InstagramChecker() {
  const [handle, setHandle] = useState("");
  const [ans, setAns] = useState<(Ans | null)[]>(IG_Q.map(() => null));
  const [done, setDone] = useState(false);
  const [err, setErr] = useState("");
  const total = IG_Q.reduce((s, x) => s + x.w, 0);
  const score = Math.round((IG_Q.reduce((s, x, i) => s + x.w * (ans[i] ?? 0), 0) / total) * 100);
  const answered = ans.filter((a) => a !== null).length;
  const tips = IG_Q.map((x, i) => ({ ...x, a: ans[i] })).filter((x) => x.a !== 1).sort((a, b) => b.w - a.w);

  function finish() {
    if (answered < IG_Q.length) { setErr(`Answer all ${IG_Q.length} questions to see your score (${IG_Q.length - answered} left).`); return; }
    setErr(""); setDone(true);
    setTimeout(() => document.getElementById("ig-result")?.scrollIntoView({ behavior: "smooth", block: "start" }), 50);
  }
  function getPlan() {
    const h = handle.trim().replace(/^@/, "");
    const msg = `Hi DFE Technology! I checked my Instagram on your profile checker.${h ? `\nInstagram: @${h}` : ""}\nScore: ${score}/100\nTo improve: ${tips.slice(0, 4).map((t) => t.q.split("?")[0]).join("; ")}\nPlease help me optimise my profile.`;
    openWa(msg);
    saveLead({ source: "audit", name: "Instagram checker visitor", website: h ? `instagram.com/${h}` : "instagram", message: `Instagram profile score ${score}/100`, page: location.pathname });
  }

  return (
    <div>
      <div className="field" style={{ maxWidth: 420, marginBottom: 20 }}>
        <label htmlFor="ig-h">Your Instagram username (optional)</label>
        <input id="ig-h" className="inp" placeholder="@yourbusiness" value={handle} onChange={(e) => setHandle(e.target.value)} />
      </div>
      <ol className="ig-qs">
        {IG_Q.map((x, i) => (
          <li key={x.q}>
            <p>{x.q}</p>
            <div className="chips" role="radiogroup" aria-label={x.q}>
              {([["Yes", 1], ["Partly", 0.5], ["No", 0]] as [string, Ans][]).map(([l, v]) => (
                <label className="chip" key={l}><input type="radio" name={`ig${i}`} checked={ans[i] === v} onChange={() => { const n = [...ans]; n[i] = v; setAns(n); setDone(false); }} /><span>{l}</span></label>
              ))}
            </div>
          </li>
        ))}
      </ol>
      {err && <p className="err" role="alert">{err}</p>}
      <button className="btn btn-primary" onClick={finish}>See my Instagram score</button>
      {done && (
        <div className="chk-result" id="ig-result">
          <div className="chk-rings"><div className="chk-main"><Ring value={score} label="Profile score" size={168} /><p style={{ color: grade(score).c, fontWeight: 800 }}>{grade(score).t}</p></div></div>
          <div className="chk-cols">
            <div>
              <h3>{tips.length ? "Fix these first" : "Great profile!"}</h3>
              <ul className="chk-list">{tips.slice(0, 8).map((t) => <li key={t.q} className="bad"><span>!</span>{t.tip}</li>)}</ul>
            </div>
            <div className="chk-cta">
              <b>Want a profile that brings customers?</b>
              <p>DFE Technology can redo your bio, highlights and content plan, and run your reels every week.</p>
              <button className="btn btn-primary" onClick={getPlan}><WaIcon /> Get my free Instagram plan</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default function ScoreChecker({ initial = "web" }: { initial?: "web" | "ig" }) {
  const [tab, setTab] = useState<"web" | "ig">(initial);
  return (
    <div className="checker">
      <div className="chk-tabs" role="tablist">
        <button role="tab" aria-selected={tab === "web"} className={tab === "web" ? "on" : ""} onClick={() => setTab("web")}>Website SEO score</button>
        <button role="tab" aria-selected={tab === "ig"} className={tab === "ig" ? "on" : ""} onClick={() => setTab("ig")}>Instagram profile score</button>
      </div>
      <div className="chk-body">{tab === "web" ? <WebsiteChecker /> : <InstagramChecker />}</div>
    </div>
  );
}
