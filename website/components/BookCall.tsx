"use client";
import { useMemo, useState } from "react";
import { site, waLink } from "@/lib/site";
import { submitLead } from "@/lib/leads";
import { trackLead } from "@/lib/track";

const topics = ["Website", "Mobile app", "Digital marketing", "School / ERP software", "Game", "Something else"];
const slots = ["Morning (10 am – 1 pm)", "Afternoon (1 – 5 pm)", "Evening (5 – 8 pm)"];

function nextDays(n: number) {
  const out: { value: string; label: string }[] = [];
  const d = new Date();
  for (let i = 0; out.length < n && i < n + 3; i++) {
    const x = new Date(d.getFullYear(), d.getMonth(), d.getDate() + i);
    const label = i === 0 ? "Today" : i === 1 ? "Tomorrow" : x.toLocaleDateString("en-IN", { weekday: "short", day: "numeric", month: "short" });
    out.push({ value: x.toLocaleDateString("en-IN", { weekday: "short", day: "numeric", month: "short" }), label });
  }
  return out;
}

export default function BookCall() {
  const days = useMemo(() => nextDays(6), []);
  const [state, setState] = useState<"idle" | "sending" | "done" | "fail">("idle");
  const [err, setErr] = useState("");
  const [booked, setBooked] = useState({ name: "", phone: "", when: "" });

  async function onSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    const name = String(f.get("name") || "").trim();
    const phone = String(f.get("phone") || "").replace(/[^\d+]/g, "");
    const email = String(f.get("email") || "").trim();
    const day = String(f.get("day") || ""); const slot = String(f.get("slot") || "");
    const needs = f.getAll("topic").map(String);
    if (!name) return setErr("Enter your name so we know who to ask for.");
    if (phone.replace(/\D/g, "").length < 10) return setErr("Enter a 10-digit mobile number we can call.");
    if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return setErr("Check your email address, or leave it empty.");
    if (!day || !slot) return setErr("Pick a day and a time for the call.");
    setErr(""); setState("sending");
    const when = `${day}, ${slot}`;
    const ok = await submitLead({ source: "call", name, phone, email, business: String(f.get("business") || "").trim(), needs, when, message: String(f.get("message") || "").trim(), page: location.pathname });
    if (ok) { trackLead("form"); setBooked({ name, phone, when }); setState("done"); }
    else setState("fail");
  }

  if (state === "done") return (
    <div className="book-done" role="status">
      <span className="eyebrow">Call booked</span>
      <h2>Thanks, {booked.name.split(" ")[0]}. Your call is booked.</h2>
      <p className="lede">We&apos;ll call you on <b>{booked.phone}</b> on <b>{booked.when}</b>, and confirm the exact time on WhatsApp first.</p>
      <p className="book-alt">Need to talk sooner? Call <a href={`tel:${site.phone.replace(/\s/g, "")}`}>{site.phone}</a> or <a href={waLink(`Hi DFE Technology! I just booked a call for ${booked.when}.`)} target="_blank" rel="noopener">message us on WhatsApp</a>.</p>
    </div>
  );

  return (
    <form className="form book" noValidate onSubmit={onSubmit}>
      <div className="two">
        <div className="field"><label htmlFor="bk-name">Your name</label><input className="inp" id="bk-name" name="name" autoComplete="name" placeholder="Full name" /></div>
        <div className="field"><label htmlFor="bk-phone">Mobile number</label><input className="inp" id="bk-phone" name="phone" type="tel" inputMode="tel" autoComplete="tel" placeholder="10-digit mobile" /></div>
      </div>
      <div className="two">
        <div className="field"><label htmlFor="bk-email">Email <small>(optional)</small></label><input className="inp" id="bk-email" name="email" type="email" autoComplete="email" placeholder="you@business.com" /></div>
        <div className="field"><label htmlFor="bk-biz">Business name <small>(optional)</small></label><input className="inp" id="bk-biz" name="business" autoComplete="organization" placeholder="Your business" /></div>
      </div>
      <fieldset><legend>What do you want to talk about?</legend>
        <div className="chips">{topics.map((t) => <label className="chip" key={t}><input type="checkbox" name="topic" value={t} /><span>{t}</span></label>)}</div>
      </fieldset>
      <fieldset><legend>Pick a day</legend>
        <div className="chips">{days.map((d, i) => <label className="chip" key={d.value}><input type="radio" name="day" value={d.value} defaultChecked={i === 1} /><span>{d.label}</span></label>)}</div>
      </fieldset>
      <fieldset><legend>Pick a time</legend>
        <div className="chips">{slots.map((s) => <label className="chip" key={s}><input type="radio" name="slot" value={s} /><span>{s}</span></label>)}</div>
      </fieldset>
      <div className="field"><label htmlFor="bk-msg">Anything we should know? <small>(optional)</small></label><textarea className="inp" id="bk-msg" name="message" placeholder="Your goal, current website, budget…" /></div>
      <p className="err" role="alert">{err}{state === "fail" && <>We couldn&apos;t send your booking. Please call <a href={`tel:${site.phone.replace(/\s/g, "")}`}>{site.phone}</a> or <a href={waLink("Hi DFE Technology! I'd like to book a call.")} target="_blank" rel="noopener">WhatsApp us</a>.</>}</p>
      <button className="btn btn-primary" type="submit" disabled={state === "sending"} style={{ minHeight: 56 }}>{state === "sending" ? "Booking your call…" : "Book my free call"}</button>
      <p className="book-note">Free 20-minute call. No obligation.</p>
    </form>
  );
}
