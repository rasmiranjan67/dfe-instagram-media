import type { MetadataRoute } from "next";
import { services, site } from "@/lib/site";
import { getPosts } from "@/lib/posts";
import { cities } from "@/lib/odisha";
import { caseStudies } from "@/lib/casestudies";
export const dynamic = "force-static";
export default function sitemap(): MetadataRoute.Sitemap {
  const now = new Date();
  return [
    { url: `${site.url}/`, lastModified: now, changeFrequency: "weekly", priority: 1 },
    ...services.map((s) => ({ url: `${site.url}/services/${s.slug}/`, lastModified: now, changeFrequency: "monthly" as const, priority: 0.9 })),
    { url: `${site.url}/free-seo-check/`, lastModified: now, changeFrequency: "monthly", priority: 0.9 },
    { url: `${site.url}/book-a-call/`, lastModified: now, changeFrequency: "monthly", priority: 0.9 },
    { url: `${site.url}/about/`, lastModified: now, changeFrequency: "monthly", priority: 0.8 },
    { url: `${site.url}/pricing/`, lastModified: now, changeFrequency: "monthly", priority: 0.9 },
    { url: `${site.url}/case-studies/`, lastModified: now, changeFrequency: "monthly", priority: 0.8 },
    ...caseStudies.map((c) => ({ url: `${site.url}/case-studies/${c.slug}/`, lastModified: now, changeFrequency: "monthly" as const, priority: 0.7 })),
    { url: `${site.url}/our-work/`, lastModified: now, changeFrequency: "monthly", priority: 0.8 },
    { url: `${site.url}/odisha/`, lastModified: now, changeFrequency: "weekly", priority: 0.95 },
    ...cities.map((c) => ({ url: `${site.url}/odisha/${c.slug}/`, lastModified: now, changeFrequency: "monthly" as const, priority: 0.85 })),
    { url: `${site.url}/blog/`, lastModified: now, changeFrequency: "daily", priority: 0.8 },
    ...getPosts().map((p) => ({ url: `${site.url}/blog/${p.slug}/`, lastModified: new Date(p.updated || p.date), changeFrequency: "monthly" as const, priority: 0.7 })),
  ];
}
