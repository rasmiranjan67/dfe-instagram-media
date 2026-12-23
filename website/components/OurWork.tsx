import { clients, products } from "@/lib/work";

export default function OurWork({ heading = true }: { heading?: boolean }) {
  return (
    <>
      {heading && <div className="head"><h2>Trusted by businesses, schools and organisations.</h2><p className="lede">Some of the clients we have built for, and the products we build and run ourselves.</p></div>}
      <div className="clients">
        {clients.map((c) => c.url
          ? <a key={c.name} className="client" href={c.url} target="_blank" rel="noopener"><b>{c.name}</b><span>{c.sector}</span><em>{c.work}</em><small>Visit site ›</small></a>
          : <div key={c.name} className="client"><b>{c.name}</b><span>{c.sector}</span><em>{c.work}</em></div>)}
      </div>
      <h3 style={{ margin: "56px 0 20px", fontSize: 26 }}>Our own products</h3>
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
