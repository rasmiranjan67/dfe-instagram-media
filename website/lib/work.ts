// Real DFE Technology clients and own products (provided by the owner).
// Add a `url` to any entry once you have the live link; it then becomes clickable.
export type Client = { key: string; name: string; sector: string; work: string; url?: string; dark?: boolean };
export const clients: Client[] = [
  { key: "pvm", name: "Prayash Vidya Mandir", sector: "School · Jajpur, Odisha", work: "Website, school management system, ERP and all software", url: "https://pvmodisha.in/" },
  { key: "gps", name: "Gurukul Public School", sector: "School · Odisha", work: "Website and digital marketing", url: "https://gpscodisha.in/" },
  { key: "ossrc", name: "OSSRC", sector: "Odisha Social Science Research & Consultancy", work: "Website", url: "https://ossrc.in/" },
  { key: "gb", name: "GB Trader", sector: "Car marketplace · UK", work: "ERP software and website management", url: "https://gbtrader.co.uk/" },
  { key: "trucks99", name: "Trucks99", sector: "Truck marketplace", work: "Website, Android and iOS apps", url: "https://trucks99.com/" },
  { key: "oldbury", name: "Oldbury Cars", sector: "Automotive", work: "Website and full business automation ERP", url: "https://oldburycar.web.app/" },
  { key: "silvara", name: "Silvara Global", sector: "925 sterling silver jewellery", work: "E-commerce website", url: "https://silvaraglobal.com/" },
  { key: "broadway", name: "Broadway Realty", sector: "Real estate brokerage · Canada", work: "Website", url: "https://broadwayrealty.ca/", dark: true },
  { key: "clicky", name: "ClickyFinder", sector: "Real estate photography & 3D tours", work: "Website", url: "https://www.clickyfinder.com/" },
  { key: "gospel", name: "Gospel To The World Ministries", sector: "Non-profit", work: "Website", url: "https://churchwebsite-ad222.web.app/" },
  { key: "grow", name: "Grow Trade", sector: "Trading", work: "Website and digital marketing" },
  { key: "sundar", name: "Sundar Filling Station", sector: "Fuel station", work: "Digital marketing" },
];

export type Product = { name: string; kind: string; text: string; url?: string; cta?: string };
export const products: Product[] = [
  { name: "Color Clash: Paint the Map", kind: "Mobile game · Google Play", text: "Our own mobile game, designed, built and published on Google Play by the DFE Technology team.", url: "https://play.google.com/store/apps/details?id=com.dfe.colorclash", cta: "Get it on Google Play" },
  { name: "Bhakti: Aarti, Mantra & Jaap", kind: "Devotional app · Google Play", text: "Our own devotional app for aarti, mantras and jaap, with Bhagavad Gita content and short videos, built and run end to end by DFE Technology.", url: "https://play.google.com/store/apps/details?id=com.rasmiranjan.bhakti", cta: "Get it on Google Play" },
  { name: "School Attendance System", kind: "Web + mobile · For schools", text: "Attendance management for schools that instantly notifies parents when their child is marked present or absent, with reports for teachers and management." },
];
