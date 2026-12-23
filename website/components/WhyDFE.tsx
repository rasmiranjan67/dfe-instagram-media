import Link from "next/link";
import { clients } from "@/lib/work";

export const pillars = [
  { letter: "D", word: "Discipline", line: "We do what we say, when we say it.",
    points: ["Written scope, price and deadline before any work starts", "Fixed milestones with a demo at each one", "Clean code, backups and security on every project"] },
  { letter: "F", word: "Focus", line: "One goal: more customers for you.",
    points: ["Every page, app screen and post is built to get enquiries", "One team for design, development and marketing", "We say no to features that don't help your business"] },
  { letter: "E", word: "Execution", line: "Shipped, live and working.",
    points: ["Websites, apps, ERP and games launched for real clients", "Our own apps live on Google Play", "Support and marketing after launch, not just handover"] },
];

export default function WhyDFE({ link = true }: { link?: boolean }) {
  const countries = new Set(["India", "UK", "Canada"]).size;
  const stats = [
    { n: `${clients.length}+`, l: "clients served" },
    { n: `${countries}`, l: "countries: India, UK, Canada" },
    { n: "2", l: "own apps live on Google Play" },
    { n: "4", l: "services under one roof" },
  ];
  return (
    <div className="why">
      <div className="why-top">
        <p className="why-kicker">Why choose DFE Technology</p>
        <h2 className="why-title"><span>D</span>iscipline. <span>F</span>ocus. <span>E</span>xecution.</h2>
        <p className="lede">Our name is our promise. DFE stands for Discipline, Focus and Execution: the three habits behind every website, app, game and campaign we deliver.</p>
      </div>
      <div className="pillars">
        {pillars.map((p) => (
          <article key={p.word} className="pillar">
            <span className="big" aria-hidden>{p.letter}</span>
            <h3>{p.word}</h3>
            <p className="line">{p.line}</p>
            <ul>{p.points.map((x) => <li key={x}>{x}</li>)}</ul>
          </article>
        ))}
      </div>
      <div className="stats">{stats.map((s) => <div key={s.l}><b>{s.n}</b><span>{s.l}</span></div>)}</div>
      {link && <p style={{ marginTop: 28, display: "flex", gap: 12, flexWrap: "wrap" }}><Link className="btn btn-line" href="/about/">About DFE Technology</Link><Link className="btn btn-line" href="/case-studies/">See case studies</Link></p>}
    </div>
  );
}
