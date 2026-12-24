import { homeFaqs, services, site, type Service } from "./site";
const addr = () => ({
  "@type": "PostalAddress",
  ...(site.city ? { addressLocality: site.city } : {}),
  ...(site.region ? { addressRegion: site.region } : {}),
  addressCountry: site.countryCode,
});
export const orgSchema = () => ({
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": ["Organization", "ProfessionalService"],
      "@id": `${site.url}/#org`,
      name: site.name,
      alternateName: ["DFE Technology Odisha", "DFE Technology India", "dfetechnology.in", "DFE (Discipline, Focus, Execution) Technology"],
      slogan: "Discipline. Focus. Execution.",
      founder: { "@type": "Person", name: "Rasmiranjan Mohanty" },
      url: `${site.url}/`,
      logo: { "@type": "ImageObject", url: `${site.url}/logo.png` },
      image: `${site.url}/og.png`,
      description: site.description,
      email: site.email,
      telephone: site.phone,
      address: { "@type": "PostalAddress", streetAddress: "3rd Floor, DN School", addressLocality: "Khandagiri, Bhubaneswar", addressRegion: "Odisha", postalCode: "751030", addressCountry: "IN" },
      areaServed: [{ "@type": "State", name: "Odisha" }, { "@type": "Country", name: "India" }],
      sameAs: [site.instagram, "https://play.google.com/store/apps/developer?id=RASMIRANJAN+MOHANTY"],
      knowsAbout: services.flatMap((s) => s.keywords),
      hasOfferCatalog: {
        "@type": "OfferCatalog",
        name: "Digital services",
        itemListElement: services.map((s) => ({ "@type": "Offer", itemOffered: { "@type": "Service", name: s.name, url: `${site.url}/services/${s.slug}/` } })),
      },
      contactPoint: { "@type": "ContactPoint", contactType: "sales", telephone: site.phone, email: site.email, availableLanguage: ["English", "Hindi"] },
    },
    { "@type": "WebSite", "@id": `${site.url}/#web`, url: `${site.url}/`, name: site.name, alternateName: ["DFE Technology Odisha", "dfetechnology.in"], publisher: { "@id": `${site.url}/#org` }, inLanguage: "en-IN" },
  ],
});
export const faqSchema = (faqs: { q: string; a: string }[]) => ({
  "@context": "https://schema.org",
  "@type": "FAQPage",
  mainEntity: faqs.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })),
});
export const serviceSchema = (s: Service) => ({
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Service",
      name: s.name,
      serviceType: s.name,
      description: s.answer,
      url: `${site.url}/services/${s.slug}/`,
      provider: { "@id": `${site.url}/#org`, "@type": "ProfessionalService", name: site.name, url: `${site.url}/` },
      areaServed: [{ "@type": "State", name: "Odisha" }, { "@type": "Country", name: "India" }],
      hasOfferCatalog: { "@type": "OfferCatalog", name: s.name, itemListElement: s.offers.map((o) => ({ "@type": "Offer", itemOffered: { "@type": "Service", name: o.title, description: o.text } })) },
    },
    {
      "@type": "BreadcrumbList",
      itemListElement: [
        { "@type": "ListItem", position: 1, name: "Home", item: `${site.url}/` },
        { "@type": "ListItem", position: 2, name: s.name, item: `${site.url}/services/${s.slug}/` },
      ],
    },
  ],
});
export { homeFaqs };
