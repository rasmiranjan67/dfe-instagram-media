// Case studies. Scope comes from the owner; features are what is visible on each live site.
// No invented results or numbers. Add an `outcome` line only with real, client-approved facts.
export type CaseStudy = {
  slug: string; key: string; name: string; location: string; industry: string; url?: string;
  summary: string; need: string; delivered: string[]; features: string[]; services: string[]; outcome?: string;
};

export const caseStudies: CaseStudy[] = [
  {
    slug: "prayash-vidya-mandir", key: "pvm", name: "Prayash Vidya Mandir", location: "Jajpur, Odisha", industry: "School", url: "https://pvmodisha.in/",
    summary: "A complete digital setup for a growing school in Jajpur: public website, school management system, ERP and day-to-day software.",
    need: "A young school needed one connected system: a website that shows parents what the school offers and takes admission enquiries, plus software to run admissions, attendance, academics and administration.",
    delivered: ["School website", "School management system", "ERP for administration", "Attendance with instant parent notifications", "Ongoing software support"],
    features: ["Admissions page and 'Register Now' admission form", "Results showcase for student achievements", "Photo gallery of student activities", "Campus, vision and principal's note pages", "One-tap call, email, Instagram, Facebook and YouTube buttons"],
    services: ["website-development", "app-development"],
  },
  {
    slug: "gurukul-public-school", key: "gps", name: "Gurukul Public School", location: "Odisha", industry: "School", url: "https://gpscodisha.in/",
    summary: "Website and ongoing digital marketing for an Odisha school.",
    need: "The school wanted a professional website and consistent online promotion to reach parents in its area.",
    delivered: ["School website", "Digital marketing"],
    features: ["School information and admissions content", "Social media and online promotion"],
    services: ["website-development", "digital-marketing"],
  },
  {
    slug: "ossrc", key: "ossrc", name: "OSSRC", location: "Odisha", industry: "Research & consultancy", url: "https://ossrc.in/",
    summary: "Website for Odisha Social Science Research & Consultancy, covering research, data management, training and an online library.",
    need: "A research organisation needed one place to present its research, training courses, publications and free learning resources.",
    delivered: ["Organisation website"],
    features: ["Research, data management and training sections", "Online library with downloadable bio-statistics lectures", "Courses and upcoming batches (SPSS, R, Stata)", "Projects, publications and achievements pages", "About, vision, mission and authorities pages"],
    services: ["website-development"],
  },
  {
    slug: "gb-trader", key: "gb", name: "GB Trader", location: "United Kingdom", industry: "Car marketplace", url: "https://gbtrader.co.uk/",
    summary: "ERP software and website management for a UK used car and van marketplace.",
    need: "A marketplace bringing together dealers and private sellers needed reliable back-office software and a well-run website.",
    delivered: ["ERP software", "Website management"],
    features: ["Search by location, make, model and price", "AI-assisted search ('I'm looking for…')", "Sell your car, car valuation and HPI check pages", "Dealer portal and dealer directory", "Vehicle delivery and garages sections"],
    services: ["website-development", "app-development"],
  },
  {
    slug: "trucks99", key: "trucks99", name: "Trucks99", location: "India", industry: "Commercial vehicle marketplace", url: "https://trucks99.com/",
    summary: "Website plus Android and iOS apps for a marketplace to buy and sell commercial vehicles.",
    need: "Buyers and sellers of trucks needed a marketplace they could use on the web and on their phones.",
    delivered: ["Marketplace website", "Android app", "iOS app"],
    features: ["Buy and sell commercial vehicles", "Same marketplace on web, Android and iOS"],
    services: ["website-development", "app-development"],
  },
  {
    slug: "oldbury-cars", key: "oldbury", name: "Oldbury Cars (SN Motors)", location: "West Midlands, UK", industry: "Used cars, parts, garage & recovery", url: "https://oldburycar.web.app/",
    summary: "Website and full business automation ERP for a used car, parts, garage and recovery business.",
    need: "One business with four services (car sales, parts, garage repairs and vehicle recovery) needed a single website and software to run it all.",
    delivered: ["Business website", "Full business automation ERP"],
    features: ["Used car listings ('On the forecourt')", "Parts finder by registration number", "Garage servicing, diagnostics and repair booking", "Breakdown and accident recovery", "'Selling your car?' enquiries and customer sign-in"],
    services: ["website-development", "app-development"],
  },
  {
    slug: "silvara-global", key: "silvara", name: "Silvara Global", location: "India", industry: "925 sterling silver jewellery", url: "https://silvaraglobal.com/",
    summary: "E-commerce website for a 925 sterling silver jewellery brand.",
    need: "A jewellery brand needed an online store that makes it easy to browse by occasion and category and buy online.",
    delivered: ["E-commerce website"],
    features: ["Shop by category: rings, earrings, bracelets, bangles, pendants, necklaces, mangalsutras", "Shop by occasion: daily, party, office and date wear", "For Her, For Him and Gifts collections", "Best sellers and fresh arrivals sections"],
    services: ["website-development"],
  },
  {
    slug: "broadway-realty", key: "broadway", name: "Broadway Realty", location: "Canada", industry: "Real estate brokerage", url: "https://broadwayrealty.ca/",
    summary: "Website for a real estate brokerage covering residential, commercial, rural and property management.",
    need: "A brokerage needed a professional site that presents all four service areas and turns visitors into buyer, seller and landlord enquiries.",
    delivered: ["Brokerage website"],
    features: ["Buy, Sell, Commercial, Rural and Property Management sections", "Featured listings", "Property evaluation and 'Thinking of selling?' enquiries", "Property management services for landlords"],
    services: ["website-development"],
  },
  {
    slug: "clickyfinder", key: "clicky", name: "ClickyFinder", location: "Canada", industry: "Real estate photography & 3D tours", url: "https://www.clickyfinder.com/",
    summary: "Website with online booking for a real estate photography, drone, RMS measurement and 3D virtual tour business.",
    need: "A real estate media business needed realtors to see services and prices clearly and book appointments online.",
    delivered: ["Business website with appointment booking"],
    features: ["Transparent pricing for photography, drone, RMS measurement and 3D tours", "Online appointment booking", "Customer login", "Team, testimonials and FAQ sections"],
    services: ["website-development"],
  },
  {
    slug: "gospel-to-the-world-ministries", key: "gospel", name: "Gospel To The World Ministries", location: "International", industry: "Non-profit / ministry", url: "https://churchwebsite-ad222.web.app/",
    summary: "Website for a family of churches, with church finder, pastors, beliefs, news and online donations.",
    need: "A ministry with many churches needed one site to share its mission, help people find a church nearby and accept support.",
    delivered: ["Ministry website"],
    features: ["Churches and 'Find a church near you'", "Pastors and Fundamental Truths pages", "News & events", "Donate page", "Contact form"],
    services: ["website-development"],
  },
  {
    slug: "grow-trade", key: "grow", name: "Grow Trade", location: "India", industry: "Trading",
    summary: "Website and ongoing digital marketing for a trading business.",
    need: "The business wanted a professional website and steady online promotion to reach more customers.",
    delivered: ["Business website", "Digital marketing"],
    features: ["Business and product information", "Social media marketing"],
    services: ["website-development", "digital-marketing"],
  },
  {
    slug: "sundar-filling-station", key: "sundar", name: "Sundar Filling Station", location: "Odisha", industry: "Fuel station",
    summary: "Digital marketing for a fuel station.",
    need: "A local fuel station wanted to be easier to find and better known online in its area.",
    delivered: ["Digital marketing"],
    features: ["Local online promotion"],
    services: ["digital-marketing"],
  },
];
export const getCase = (slug: string) => caseStudies.find((c) => c.slug === slug);
