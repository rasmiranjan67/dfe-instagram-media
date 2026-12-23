// DFE Technology packages. Edit prices here; every page and the schema update automatically.
export type Plan = { name: string; price: number; unit?: string; from?: boolean; best?: boolean; for: string; features: string[] };
export type Group = { id: string; title: string; note: string; service?: string; plans: Plan[] };

export const groups: Group[] = [
  {
    id: "websites", title: "Website packages", note: "One-time price. Domain and hosting at actual cost.", service: "website-development",
    plans: [
      { name: "Starter Website", price: 599, from: true, for: "Shops, freelancers, new businesses", features: ["One-page website", "Mobile-friendly design", "WhatsApp & call buttons", "Contact form", "Basic Google SEO setup", "Extra pages ₹999 each"] },
      { name: "Business Website", price: 14999, best: true, for: "Growing businesses, clinics, schools", features: ["Up to 12 pages", "Custom design in your brand colours", "Blog for SEO", "Google Business Profile setup", "Speed optimisation & schema SEO", "Enquiry form saved to dashboard", "1 month free changes"] },
      { name: "E-commerce Store", price: 29999, for: "Brands selling online", features: ["Up to 100 products", "Payment gateway (UPI, cards)", "Orders & inventory dashboard", "Coupons & WhatsApp ordering", "Shipping integration", "Product SEO"] },
      { name: "Custom Web App / Portal", price: 59999, from: true, for: "Marketplaces, portals, dashboards", features: ["Custom features to your process", "User logins & admin panel", "Payments & notifications", "Scalable cloud hosting", "Fixed quote after requirement call"] },
    ],
  },
  {
    id: "apps", title: "Mobile app packages", note: "One-time price. Play Store / App Store accounts are in your name.", service: "app-development",
    plans: [
      { name: "App Starter", price: 49999, from: true, for: "First app, simple ideas", features: ["Android app", "Up to 8 screens", "Login & cloud database", "Push notifications", "Play Store publishing"] },
      { name: "Business App", price: 99999, from: true, best: true, for: "Bookings, ordering, services", features: ["Android + iOS", "Admin panel", "Payments (UPI, cards)", "Push notifications", "Play Store & App Store publishing", "3 months support"] },
      { name: "Marketplace / Advanced App", price: 199999, from: true, for: "Multi-vendor, delivery, on-demand", features: ["Customer, vendor & admin apps", "Live tracking, chat, wallet", "Web dashboard", "Scalable backend", "Fixed quote after requirement call"] },
    ],
  },
  {
    id: "marketing", title: "Digital marketing (monthly)", note: "Monthly fee. Ad budget is paid by you directly to Meta / Google.", service: "digital-marketing",
    plans: [
      { name: "Local SEO", price: 5999, unit: "/month", for: "Get found on Google Maps", features: ["Google Business Profile management", "Weekly Google posts", "Review strategy", "Local citations & listings", "Monthly ranking report"] },
      { name: "Social Starter", price: 7999, unit: "/month", for: "Regular, professional social media", features: ["12 posts a month (incl. 4 reels)", "Instagram + Facebook", "Captions & hashtags", "Monthly report"] },
      { name: "Growth", price: 14999, unit: "/month", best: true, for: "Businesses that want leads", features: ["20 posts a month (incl. 8 reels)", "Meta ads management", "Local SEO included", "2 blog articles a month", "Monthly report & call"] },
      { name: "Performance Pro", price: 29999, unit: "/month", for: "Serious growth across channels", features: ["30 posts a month (incl. 12 reels)", "Meta + Google ads management", "Full SEO with 4 articles a month", "Landing page optimisation", "Weekly reporting"] },
    ],
  },
  {
    id: "software", title: "School & business software", note: "Setup price plus a yearly support plan. SMS/WhatsApp message charges at actual cost.", service: "app-development",
    plans: [
      { name: "School Management System", price: 24999, from: true, best: true, for: "Schools and coaching centres", features: ["Admissions, students & staff", "Attendance with instant parent notifications", "Fees, receipts & reports", "Exams & report cards", "Parent & teacher app access", "Yearly support from ₹9,999"] },
      { name: "Business ERP / Automation", price: 49999, from: true, for: "Shops, garages, dealers, traders", features: ["Inventory, sales & billing", "Customer & job tracking", "Staff roles & permissions", "Reports & dashboards", "Built around your workflow"] },
    ],
  },
  {
    id: "games", title: "Game development", note: "One-time price. We have published our own game on Google Play.", service: "game-development",
    plans: [
      { name: "Branded Web Mini-game", price: 24999, from: true, for: "Campaigns, events, promotions", features: ["Plays in the browser", "Your branding & prizes", "Leaderboard & lead capture", "Shareable link"] },
      { name: "Casual Mobile Game", price: 39999, from: true, for: "Hyper-casual & puzzle games", features: ["Android game", "Ads & in-app purchase setup", "Play Store publishing", "Analytics"] },
      { name: "Full Mobile Game", price: 149999, from: true, for: "Original game ideas", features: ["Android + iOS", "Custom art & levels", "Monetisation strategy", "Live updates after launch"] },
    ],
  },
];

export const extras = [
  { name: "Website care plan (updates, backups, security)", price: "₹4,999/year" },
  { name: "Extra website page", price: "₹999/page" },
  { name: "Logo design", price: "₹2,999" },
  { name: "Free website audit", price: "Free" },
];

export const inr = (n: number) => "₹" + n.toLocaleString("en-IN");
