const rows: [string, string, string, string][] = [
  ["Strategy for your business and local market", "yes", "no", "Sometimes"],
  ["Custom design, not a reused template", "yes", "no", "Sometimes"],
  ["Google SEO, Google Maps and AI-search setup", "yes", "Basic", "Sometimes"],
  ["WhatsApp enquiries and lead tracking built in", "yes", "no", "Sometimes"],
  ["Apps, ERP, school software and games too", "yes", "no", "Rarely"],
  ["Written quote, deadline and milestones", "yes", "no", "Sometimes"],
  ["Real people to call when something breaks", "yes", "no", "Sometimes"],
  ["Marketing, reels and ads after launch", "yes", "no", "no"],
  ["You own the code, domain and accounts", "yes", "Locked to platform", "Sometimes"],
];
const cell = (v: string) => (v === "yes" ? <span className="yes" aria-label="Yes">✓</span> : v === "no" ? <span className="no" aria-label="No">✕</span> : <span className="no">{v}</span>);

export default function AiEra() {
  return (
    <>
      <div className="head">
        <h2>In the AI era, why hire DFE and not an AI builder or a freelancer?</h2>
        <p className="lede">AI tools can make a page in minutes, and freelancers can be cheap. But a page isn't a business result. We use AI to work faster, and experienced people to make sure it's right for your customers, ranks on Google and keeps working.</p>
      </div>
      <div className="ai-points">
        <div><b>AI speed</b><span>We use AI for research, content drafts, testing and automation, so you get more done for the same budget.</span></div>
        <div><b>Human judgement</b><span>Real designers, developers and marketers check every page, feature and campaign before it goes live.</span></div>
        <div><b>One accountable team</b><span>Website, app, software and marketing from one team, with written deadlines and support after launch.</span></div>
      </div>
      <div className="scroll" style={{ marginTop: 28 }}>
        <table className="compare">
          <thead><tr><th scope="col">What you get</th><th scope="col" className="us">DFE Technology</th><th scope="col">AI website builders</th><th scope="col">Typical freelancer</th></tr></thead>
          <tbody>{rows.map((r) => <tr key={r[0]}><td>{r[0]}</td><td className="us">{cell(r[1])}</td><td>{cell(r[2])}</td><td>{cell(r[3])}</td></tr>)}</tbody>
        </table>
      </div>
    </>
  );
}
