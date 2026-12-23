import Link from "next/link";
import { cities } from "@/lib/odisha";

const short = (n: string) => n.replace(/ \(.*\)/, "");
const groups: { title: string; items: [string, string][] }[] = [
  { title: "Websites", items: [
    ["Website design company in Odisha", "/services/website-development/"],
    ["Website development company in Bhubaneswar", "/odisha/bhubaneswar/"],
    ["Website designer in Cuttack", "/odisha/cuttack/"],
    ["E-commerce website development", "/services/website-development/"],
    ["Business website price in India", "/pricing/#websites"],
    ["Website redesign and speed optimisation", "/services/website-development/"],
    ["School website design", "/case-studies/prayash-vidya-mandir/"],
  ] },
  { title: "Apps & software", items: [
    ["Mobile app development company in Odisha", "/services/app-development/"],
    ["Android and iOS app developers", "/services/app-development/"],
    ["App development cost in India", "/pricing/#apps"],
    ["School management software in Odisha", "/pricing/#software"],
    ["Attendance app with parent notifications", "/our-work/"],
    ["Business ERP software", "/pricing/#software"],
    ["Marketplace app development", "/case-studies/trucks99/"],
  ] },
  { title: "Marketing & SEO", items: [
    ["Digital marketing agency in Odisha", "/services/digital-marketing/"],
    ["SEO company in Bhubaneswar", "/odisha/bhubaneswar/"],
    ["Local SEO and Google Maps ranking", "/pricing/#marketing"],
    ["Instagram marketing and reels", "/services/digital-marketing/"],
    ["Meta and Google ads management", "/services/digital-marketing/"],
    ["Free website SEO checker", "/free-seo-check/"],
    ["Instagram profile score", "/free-seo-check/"],
  ] },
  { title: "Games", items: [
    ["Game development company in India", "/services/game-development/"],
    ["Mobile game developers in Odisha", "/services/game-development/"],
    ["Branded web mini-games", "/pricing/#games"],
    ["Unity and HTML5 game development", "/services/game-development/"],
  ] },
];

export default function PopularSearches() {
  return (
    <>
      <div className="head"><h2>Popular searches we help with</h2><p className="lede">Whatever you searched for, here's the right page.</p></div>
      <div className="ps-grid">
        {groups.map((g) => (
          <div key={g.title}><h3>{g.title}</h3><ul>{g.items.map(([t, h]) => <li key={t}><Link href={h}>{t}</Link></li>)}</ul></div>
        ))}
      </div>
      <h3 style={{ margin: "36px 0 14px", fontSize: 20 }}>Website, app and digital marketing services across Odisha</h3>
      <p className="ps-cities">{cities.map((c, i) => <span key={c.slug}><Link href={`/odisha/${c.slug}/`}>Web design & marketing in {short(c.name)}</Link>{i < cities.length - 1 ? " · " : ""}</span>)}</p>
    </>
  );
}
