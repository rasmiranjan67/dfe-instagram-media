// Odisha cities DFE Technology serves. Each entry has its own local context so
// every city page is genuinely different (no copy-paste doorway pages).
export type City = {
  slug: string;
  name: string;
  district: string;
  context: string; // what the local economy looks like
  sectors: string[]; // business types we focus on there
  ideas: { title: string; text: string }[]; // service ideas specific to the city
  nearby: string[];
};

export const cities: City[] = [
  {
    slug: "bhubaneswar", name: "Bhubaneswar", district: "Khordha",
    context: "Odisha's capital and its biggest IT and startup hub, with tech parks around Infocity and Patia, large colleges and universities, private hospitals and a fast-growing real estate market.",
    sectors: ["IT and startups", "Education and coaching", "Hospitals and clinics", "Real estate", "Restaurants and cafés"],
    ideas: [
      { title: "Startup MVPs", text: "Launch a web or mobile app quickly to test your idea with real users before raising money." },
      { title: "Coaching and college websites", text: "Course pages, admission enquiry forms and fee information that parents and students can find on Google." },
      { title: "Clinic booking", text: "Appointment booking on your website and WhatsApp, plus a Google Business Profile that shows up for 'near me' searches." },
    ],
    nearby: ["Khordha", "Jatni", "Pipili", "Cuttack"],
  },
  {
    slug: "cuttack", name: "Cuttack", district: "Cuttack",
    context: "Odisha's old commercial capital, known for silver filigree (tarakasi), textiles and busy wholesale markets, and home to the Orissa High Court and many legal and professional firms.",
    sectors: ["Wholesale and retail traders", "Jewellery and handicrafts", "Textile shops", "Lawyers and CA firms", "Schools"],
    ideas: [
      { title: "Online catalogues for traders", text: "Show your full product range with WhatsApp ordering so retailers across Odisha can order from you." },
      { title: "Silver filigree e-commerce", text: "Sell handcrafted jewellery and gifts online across India with an online store and Instagram marketing." },
      { title: "Professional firm websites", text: "Clean, trustworthy sites for advocates and CA firms that list practice areas and make booking a consultation simple." },
    ],
    nearby: ["Bhubaneswar", "Choudwar", "Athagarh", "Salipur"],
  },
  {
    slug: "rourkela", name: "Rourkela", district: "Sundargarh",
    context: "The Steel City of Odisha, built around the Rourkela Steel Plant, with many industrial suppliers, contractors and engineering students from NIT Rourkela.",
    sectors: ["Industrial suppliers", "Contractors and engineering firms", "Education", "Retail", "Healthcare"],
    ideas: [
      { title: "B2B supplier websites", text: "Product and capability pages that help procurement teams find and shortlist you." },
      { title: "Lead generation for contractors", text: "Google Ads and SEO aimed at the specific services companies in the region search for." },
      { title: "Student and coaching apps", text: "Learning apps and test-prep platforms for the area's students." },
    ],
    nearby: ["Sundargarh", "Rajgangpur", "Bonai", "Jharsuguda"],
  },
  {
    slug: "berhampur", name: "Berhampur (Brahmapur)", district: "Ganjam",
    context: "The commercial centre of southern Odisha, famous for Berhampuri silk, with strong trade links to Andhra Pradesh and a large medical and education community.",
    sectors: ["Silk and textile businesses", "Traders", "Hospitals and diagnostic centres", "Education", "Food businesses"],
    ideas: [
      { title: "Berhampuri silk online", text: "Take silk sarees and textiles to buyers across India with an online store and reels." },
      { title: "Diagnostic and clinic sites", text: "Test lists, home sample booking and WhatsApp reports for patients." },
      { title: "Bilingual marketing", text: "Odia and English content that reaches customers across Ganjam and nearby districts." },
    ],
    nearby: ["Gopalpur", "Chhatrapur", "Aska", "Hinjilicut"],
  },
  {
    slug: "sambalpur", name: "Sambalpur", district: "Sambalpur",
    context: "The main city of western Odisha and the home of Sambalpuri handloom, close to the Hirakud Dam, with a growing education and services sector.",
    sectors: ["Handloom and textiles", "Tourism", "Education", "Retail", "Healthcare"],
    ideas: [
      { title: "Sambalpuri handloom e-commerce", text: "Sell sarees, fabrics and handloom products directly to customers across India." },
      { title: "Tourism websites", text: "Booking-ready sites for hotels and tour operators around Hirakud and western Odisha." },
      { title: "Local SEO", text: "Rank for searches across Sambalpur, Bargarh, Jharsuguda and Burla." },
    ],
    nearby: ["Burla", "Bargarh", "Jharsuguda", "Rairakhol"],
  },
  {
    slug: "puri", name: "Puri", district: "Puri",
    context: "One of India's best-known pilgrimage and beach towns, centred on the Jagannath Temple, where hotels, guest houses, restaurants and tour operators depend on visitors finding them online.",
    sectors: ["Hotels and guest houses", "Tour and travel operators", "Restaurants", "Handicrafts", "Event services"],
    ideas: [
      { title: "Direct-booking hotel websites", text: "Reduce commission by letting guests book and enquire on your own site and WhatsApp." },
      { title: "Google Maps visibility", text: "Rank for searches like 'hotel near Puri beach' with an optimised Google Business Profile." },
      { title: "Reels for travellers", text: "Short videos that show your rooms, food and location to people planning a trip." },
    ],
    nearby: ["Konark", "Pipili", "Satapada", "Brahmagiri"],
  },
  {
    slug: "balasore", name: "Balasore (Baleswar)", district: "Balasore",
    context: "A trade and education centre in north Odisha near Chandipur beach, with agriculture, fisheries and growing retail and healthcare businesses.",
    sectors: ["Retail and wholesale", "Fisheries and agri-business", "Healthcare", "Education", "Tourism"],
    ideas: [
      { title: "Agri and fisheries B2B sites", text: "Show products, certifications and contact details for buyers in other states." },
      { title: "Clinic and hospital marketing", text: "Doctor profiles, appointment booking and local search visibility." },
      { title: "Chandipur tourism", text: "Websites and social media for resorts and stays near the beach." },
    ],
    nearby: ["Chandipur", "Jaleswar", "Soro", "Bhadrak"],
  },
  {
    slug: "bhadrak", name: "Bhadrak", district: "Bhadrak",
    context: "A busy market town in north-east Odisha with agriculture trade, retail shops and schools serving the surrounding villages.",
    sectors: ["Retail shops", "Agri trade", "Schools and coaching", "Clinics", "Electronics and mobile shops"],
    ideas: [
      { title: "Shop websites with WhatsApp orders", text: "Let customers browse and order from your shop without visiting." },
      { title: "School and coaching sites", text: "Admissions, results and notices in one place." },
      { title: "Facebook and Instagram ads", text: "Reach customers in Bhadrak and nearby blocks on a small budget." },
    ],
    nearby: ["Basudevpur", "Chandbali", "Dhamnagar", "Balasore"],
  },
  {
    slug: "baripada", name: "Baripada", district: "Mayurbhanj",
    context: "The headquarters of Mayurbhanj district and the gateway to Similipal National Park, with tourism, education and local trade.",
    sectors: ["Tourism and eco-stays", "Education", "Retail", "Tribal crafts", "Healthcare"],
    ideas: [
      { title: "Similipal tourism websites", text: "Bookings and enquiries for eco-stays, guides and travel operators." },
      { title: "Crafts online", text: "Sell tribal art and handicrafts to buyers across India." },
      { title: "Local search", text: "Show up for searches in Baripada and across Mayurbhanj." },
    ],
    nearby: ["Similipal", "Rairangpur", "Karanjia", "Udala"],
  },
  {
    slug: "jharsuguda", name: "Jharsuguda", district: "Jharsuguda",
    context: "An industrial town in western Odisha with aluminium and power industries and an airport, creating demand from suppliers, contractors, hotels and services.",
    sectors: ["Industrial suppliers", "Hotels", "Transport and logistics", "Retail", "Education"],
    ideas: [
      { title: "Supplier and vendor websites", text: "Make it easy for large plants to find and verify your company." },
      { title: "Hotel booking sites", text: "Direct bookings from business travellers flying into Jharsuguda." },
      { title: "Logistics apps", text: "Simple apps to track vehicles, trips and deliveries." },
    ],
    nearby: ["Brajarajnagar", "Belpahar", "Sambalpur", "Rourkela"],
  },
  {
    slug: "angul", name: "Angul", district: "Angul",
    context: "An industrial district with aluminium, power and coal-mining operations around Angul and Talcher, and a large base of contractors and service providers.",
    sectors: ["Industrial contractors", "Equipment and spares suppliers", "Transport", "Hotels", "Retail"],
    ideas: [
      { title: "Contractor websites", text: "Show your projects, safety record and services to plant procurement teams." },
      { title: "Inventory and field apps", text: "Apps for site attendance, equipment tracking and daily reports." },
      { title: "Google Ads for B2B", text: "Reach decision-makers searching for your services in the Angul–Talcher belt." },
    ],
    nearby: ["Talcher", "Dhenkanal", "Athmallik", "Chhendipada"],
  },
  {
    slug: "jeypore", name: "Jeypore", district: "Koraput",
    context: "The main town of the Koraput region, known for its hills, coffee and tribal culture, with growing tourism, education and retail.",
    sectors: ["Tourism and homestays", "Coffee and agri products", "Education", "Retail", "Healthcare"],
    ideas: [
      { title: "Koraput tourism websites", text: "Homestay and tour booking sites with WhatsApp enquiries." },
      { title: "Coffee and agri brands", text: "Online stores and branding for local produce." },
      { title: "School and college sites", text: "Admissions and notices for institutions in the region." },
    ],
    nearby: ["Koraput", "Sunabeda", "Borigumma", "Kotpad"],
  },
  {
    slug: "paradip", name: "Paradip", district: "Jagatsinghpur",
    context: "One of India's major ports, with a refinery, fertiliser and logistics businesses, and many shipping, clearing and transport companies.",
    sectors: ["Shipping and logistics", "Clearing and forwarding agents", "Industrial suppliers", "Hotels", "Retail"],
    ideas: [
      { title: "Logistics company websites", text: "Services, fleet and quote request forms for shippers." },
      { title: "Tracking apps", text: "Simple apps for shipment and truck tracking." },
      { title: "B2B SEO", text: "Rank for port and logistics searches across India." },
    ],
    nearby: ["Jagatsinghpur", "Kujang", "Ersama", "Cuttack"],
  },
  {
    slug: "keonjhar", name: "Keonjhar (Kendujhar)", district: "Keonjhar",
    context: "A mining district rich in iron ore, with mining contractors, transporters and a scenic tourism circuit of waterfalls.",
    sectors: ["Mining contractors", "Transport", "Hotels and tourism", "Retail", "Education"],
    ideas: [
      { title: "Mining contractor websites", text: "Capabilities, equipment and compliance details for clients." },
      { title: "Fleet apps", text: "Track trucks, trips and fuel from your phone." },
      { title: "Tourism marketing", text: "Promote stays near Keonjhar's waterfalls on Instagram and Google." },
    ],
    nearby: ["Barbil", "Joda", "Anandapur", "Ghatgaon"],
  },
  {
    slug: "rayagada", name: "Rayagada", district: "Rayagada",
    context: "An industrial town in south-west Odisha with a paper industry, a large tribal population and a growing service economy.",
    sectors: ["Industrial suppliers", "Retail", "Education", "Healthcare", "NGOs"],
    ideas: [
      { title: "Supplier websites", text: "Show your products and services to local industries." },
      { title: "NGO and project websites", text: "Explain your work, share reports and receive donations online." },
      { title: "Local Google visibility", text: "Rank for searches in Rayagada and Gunupur." },
    ],
    nearby: ["Gunupur", "Muniguda", "Bissam Cuttack", "Koraput"],
  },
  {
    slug: "bargarh", name: "Bargarh", district: "Bargarh",
    context: "Known as the rice bowl of Odisha and famous for the Dhanu Jatra festival, with rice mills, agri trade and handloom.",
    sectors: ["Rice mills and agri trade", "Handloom", "Retail", "Education", "Events"],
    ideas: [
      { title: "Rice mill and agri websites", text: "Product, quality and contact pages for buyers across states." },
      { title: "Handloom online", text: "Sell Bargarh and Sambalpuri handloom directly to customers." },
      { title: "Event promotion", text: "Social media campaigns for festivals and local events." },
    ],
    nearby: ["Attabira", "Padampur", "Barpali", "Sambalpur"],
  },
  {
    slug: "balangir", name: "Balangir (Bolangir)", district: "Balangir",
    context: "A western Odisha district centre with trade, education and healthcare serving a wide rural area, and a tradition of handloom in places like Patnagarh.",
    sectors: ["Retail and trade", "Education", "Healthcare", "Handloom", "Agri business"],
    ideas: [
      { title: "Coaching and school websites", text: "Admissions, timetables and results online." },
      { title: "Clinic visibility", text: "Show up when patients search for doctors in Balangir." },
      { title: "WhatsApp-first shop sites", text: "Simple product pages that send orders straight to WhatsApp." },
    ],
    nearby: ["Titlagarh", "Patnagarh", "Kantabanji", "Sonepur"],
  },
  {
    slug: "jajpur", name: "Jajpur", district: "Jajpur",
    context: "A district with the Kalinganagar steel and industrial hub, chromite mining and an ancient temple town, creating demand from industrial and local businesses alike.",
    sectors: ["Industrial suppliers", "Contractors", "Transport", "Retail", "Education"],
    ideas: [
      { title: "Kalinganagar supplier sites", text: "Help steel plants and contractors find and trust your business." },
      { title: "Workforce and attendance apps", text: "Simple apps for contractor teams on site." },
      { title: "Local ads", text: "Facebook and Google campaigns for Jajpur Road, Vyasanagar and Kalinganagar." },
    ],
    nearby: ["Jajpur Road", "Kalinganagar", "Vyasanagar", "Chandikhole"],
  },
  {
    slug: "dhenkanal", name: "Dhenkanal", district: "Dhenkanal",
    context: "A green district town between Cuttack and Angul with education, retail and nearby industry, known for its brass craft and Kapilash temple.",
    sectors: ["Education", "Retail", "Crafts", "Healthcare", "Tourism"],
    ideas: [
      { title: "Institute websites", text: "Courses, faculty and admissions online for colleges and coaching centres." },
      { title: "Craft e-commerce", text: "Sell dhokra and brass craft across India." },
      { title: "Google Business Profile setup", text: "Get found on Google Maps for local searches." },
    ],
    nearby: ["Angul", "Kamakhyanagar", "Hindol", "Cuttack"],
  },
  {
    slug: "kendrapara", name: "Kendrapara", district: "Kendrapara",
    context: "A coastal district known for Bhitarkanika National Park, with agriculture, fisheries, tourism and local trade.",
    sectors: ["Tourism and eco-stays", "Fisheries", "Agri business", "Retail", "Education"],
    ideas: [
      { title: "Bhitarkanika tourism sites", text: "Bookings for boat tours, guides and stays." },
      { title: "Fisheries B2B", text: "Product and export enquiry pages for buyers." },
      { title: "Social media for local shops", text: "Regular posts and reels to keep customers coming back." },
    ],
    nearby: ["Pattamundai", "Aul", "Rajnagar", "Cuttack"],
  },
];

export const getCity = (slug: string) => cities.find((c) => c.slug === slug);
