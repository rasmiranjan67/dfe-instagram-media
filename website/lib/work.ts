// Real DFE Technology clients and own products (provided by the owner).
// Add a `url` to any entry once you have the live link; it then becomes clickable.
export type Client = { name: string; sector: string; url?: string };
export const clients: Client[] = [
  { name: "GB Traders", sector: "Trading" },
  { name: "Prayash Schools", sector: "Education" },
  { name: "Gurukul Public School", sector: "Education" },
  { name: "Trucks99", sector: "Automotive", url: "https://trucks99.in/" },
  { name: "Oldbury Cars", sector: "Automotive" },
  { name: "Sundar Filling Station", sector: "Fuel station" },
  { name: "Snap House", sector: "Business" },
  { name: "Grow Trade", sector: "Trading" },
  { name: "OSSRC", sector: "Organisation" },
  { name: "Silvara Global", sector: "Business" },
  { name: "Gospel To The World Ministries", sector: "Non-profit" },
];

export type Product = { name: string; kind: string; text: string; url?: string; cta?: string };
export const products: Product[] = [
  { name: "Color Clash: Paint the Map", kind: "Mobile game · Google Play", text: "Our own mobile game, designed, built and published on Google Play by the DFE Technology team.", url: "https://play.google.com/store/apps/details?id=com.dfe.colorclash", cta: "Get it on Google Play" },
  { name: "Bhakti: Aarti, Mantra & Jaap", kind: "Devotional app · Google Play", text: "Our own devotional app for aarti, mantras and jaap, with Bhagavad Gita content and short videos, built and run end to end by DFE Technology.", url: "https://play.google.com/store/apps/details?id=com.rasmiranjan.bhakti", cta: "Get it on Google Play" },
  { name: "School Attendance System", kind: "Web + mobile · For schools", text: "Attendance management for schools that instantly notifies parents when their child is marked present or absent, with reports for teachers and management." },
];
