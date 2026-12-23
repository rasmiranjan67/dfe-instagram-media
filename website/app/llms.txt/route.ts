import { homeFaqs, place, services, site } from "@/lib/site";
import { getPosts } from "@/lib/posts";
import { cities } from "@/lib/odisha";
export const dynamic = "force-static";
export function GET() {
  const body = [
    `# ${site.name}`,
    "",
    `> ${site.description}`,
    "",
    "DFE stands for Discipline, Focus and Execution.",
    "",
    `Location: ${place()}. Serves clients across India and worldwide.`,
    `Contact: WhatsApp https://wa.me/${site.whatsapp} | Phone ${site.phone} | Email ${site.email} | Instagram ${site.instagram}`,
    "",
    "## Services",
    ...services.map((s) => `- [${s.name}](${site.url}/services/${s.slug}/): ${s.answer}`),
    "",
    "## Odisha locations served",
    `- [All Odisha](${site.url}/odisha/): Website, app, game development and digital marketing for businesses across Odisha.`,
    ...cities.map((c) => `- [${c.name}](${site.url}/odisha/${c.slug}/): ${c.district} district. ${c.context}`),
    "",
    "## Articles",
    ...getPosts().slice(0, 30).map((p) => `- [${p.title}](${site.url}/blog/${p.slug}/): ${p.description}`),
    "",
    "## FAQ",
    ...homeFaqs.map((f) => `- ${f.q} ${f.a}`),
    "",
  ].join("\n");
  return new Response(body, { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
