import { inr, type Group } from "@/lib/pricing";
import { waLink } from "@/lib/site";

export default function Packages({ group }: { group: Group }) {
  return (
    <div className="pkg-group" id={group.id}>
      <div className="pkg-head"><h2>{group.title}</h2><p>{group.note}</p></div>
      <div className={`pkgs n${group.plans.length}`}>
        {group.plans.map((p) => (
          <article key={p.name} className={`pkg${p.best ? " best" : ""}`}>
            {p.best && <span className="tag">Most popular</span>}
            <h3>{p.name}</h3>
            <p className="for">{p.for}</p>
            <p className="price">{p.from && <small>from </small>}{inr(p.price)}<small>{p.unit || ""}</small></p>
            <ul>{p.features.map((f) => <li key={f}>{f}</li>)}</ul>
            <a className={`btn ${p.best ? "btn-primary" : "btn-line"}`} href={waLink(`Hi DFE Technology! I'm interested in the ${p.name} package (${inr(p.price)}${p.unit || ""}).`)} target="_blank" rel="noopener">Get this package</a>
          </article>
        ))}
      </div>
    </div>
  );
}
