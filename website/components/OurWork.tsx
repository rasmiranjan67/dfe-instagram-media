import fs from "node:fs";
import path from "node:path";
import Link from "next/link";
import { clients, products } from "@/lib/work";
import { caseStudies } from "@/lib/casestudies";

const bp = process.env.NEXT_PUBLIC_BASE_PATH || "";
const dir = path.join(process.cwd(), "public", "clients");
const logoFor = (key: string) => {
  try { const f = fs.readdirSync(dir).find((x) => x.startsWith(key + ".")); return f ? `${bp}/clients/${f}` : null; } catch { return null; }
};
export function ClientLogo({ k, name }: { k: string; name: string }) {
  const logo = logoFor(k); const c = clients.find((x) => x.key === k);
  return <span className={`logo-tile${c?.dark ? " dark" : ""}`}>{logo ? <img src={logo} alt={`${name} logo`} /> : <span className="mono">{initials(name)}</span>}</span>;
}
const initials = (n: string) => n.split(/\s+/).filter((w) => /^[A-Za-z0-9]/.test(w)).slice(0, 2).map((w) => w[0]).join("").toUpperCase();

export default function OurWork({ heading = true }: { heading?: boolean }) {
  return (
    <>
      {heading && <div className="head"><h2>Trusted by businesses, schools and organisations.</h2><p className="lede">Some of the clients we have built for, and the products we build and run ourselves.</p></div>}
      <div className="clients">
        {clients.map((c) => {
          const cs = caseStudies.find((x) => x.key === c.key);
          const inner = (<><ClientLogo k={c.key} name={c.name} /><b>{c.name}</b><span>{c.sector}</span><em>{c.work}</em>{cs && <small>Read case study ›</small>}</>);
          return cs ? <Link key={c.key} className="client" href={`/case-studies/${cs.slug}/`}>{inner}</Link> : <div key={c.key} className="client">{inner}</div>;
        })}
      </div>
      <h3 style={{ margin: "36px 0 14px", fontSize: 26 }}>Our own products</h3>
      <div className="offers">
        {products.map((p) => (
          <article key={p.name} className="offer product">
            <span className="kind">{p.kind}</span>
            <h3>{p.name}</h3>
            <p>{p.text}</p>
            {p.url && <a className="btn btn-line sm" style={{ marginTop: 18, minHeight: 44 }} href={p.url} target="_blank" rel="noopener">{p.cta || "Open"}</a>}
          </article>
        ))}
      </div>
    </>
  );
}
