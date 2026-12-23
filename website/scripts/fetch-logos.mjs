// Downloads each client's logo from their own website into public/clients/<key>.<ext>
// at build time. If a logo can't be fetched, the card falls back to a text badge.
import fs from "node:fs";
import path from "node:path";

const out = path.join(process.cwd(), "public", "clients");
fs.mkdirSync(out, { recursive: true });

const sources = {
  pvm: { site: "https://pvmodisha.in/", logo: "https://pvmodisha.in/assets/logo-CULIYabU.png" },
  gps: { site: "https://gpscodisha.in/" },
  gb: { site: "https://gbtrader.co.uk/", logo: "https://gbtrader.co.uk/gblogo.png" },
  trucks99: { site: "https://trucks99.com/", logo: "https://trucks99.com/assets/logo.png" },
  oldbury: { site: "https://oldburycar.web.app/", logo: "https://oldburycar.web.app/logo.png" },
  silvara: { site: "https://silvaraglobal.com/" },
  ossrc: { site: "https://ossrc.in/", logo: "https://ossrc.in/img/logo-navy.png" },
  gospel: { site: "https://churchwebsite-ad222.web.app/", logo: "https://churchwebsite-ad222.web.app/img/logo.png" },
  broadway: { site: "https://broadwayrealty.ca/", logo: "https://broadwayrealty.ca/images/broadway-logo.png" },
  clicky: { site: "https://www.clickyfinder.com/", logo: "https://www.clickyfinder.com/assets/logo-MmlmOl-G.png" },
};
const UA = { "User-Agent": "Mozilla/5.0 (compatible; DFE-site-build/1.0)" };

async function findLogo(site) {
  const html = await (await fetch(site, { headers: UA })).text();
  const imgs = [...html.matchAll(/<img[^>]+>/gi)].map((m) => m[0]);
  const tag = imgs.find((t) => /logo/i.test(t)) || imgs[0];
  const src = tag && (tag.match(/src=["']([^"']+)["']/i) || [])[1];
  if (src) return new URL(src.replace(/&amp;/g, "&"), site).href;
  const icon = html.match(/<link[^>]+rel=["'][^"']*apple-touch-icon[^"']*["'][^>]*href=["']([^"']+)["']/i);
  return icon ? new URL(icon[1], site).href : null;
}

for (const [key, s] of Object.entries(sources)) {
  try {
    let url = s.logo || (await findLogo(s.site));
    if (!url) throw new Error("no logo found");
    let r = await fetch(url, { headers: UA });
    if (!r.ok && s.logo) { url = await findLogo(s.site); if (url) r = await fetch(url, { headers: UA }); }
    const type = r.headers.get("content-type") || "";
    if (!r.ok || !type.startsWith("image/")) throw new Error(`HTTP ${r.status} ${type}`);
    const ext = type.includes("svg") ? "svg" : type.includes("webp") ? "webp" : type.includes("jpeg") ? "jpg" : "png";
    for (const f of fs.readdirSync(out)) if (f.startsWith(key + ".")) fs.unlinkSync(path.join(out, f));
    fs.writeFileSync(path.join(out, `${key}.${ext}`), Buffer.from(await r.arrayBuffer()));
    console.log(`[logos] ${key}: ${url}`);
  } catch (e) {
    console.log(`[logos] ${key}: skipped (${e.message})`);
  }
}
