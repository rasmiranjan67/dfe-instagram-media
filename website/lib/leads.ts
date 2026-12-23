"use client";
import { firebaseConfig, firebaseReady } from "./firebase-config";

export type LeadInput = {
  source: "project" | "audit" | "call";
  name: string; phone?: string; email?: string; business?: string; city?: string;
  needs?: string[]; stage?: string; when?: string; message?: string; website?: string; page?: string;
};

const NOTIFY_EMAIL = "dfetechnologyofficial@gmail.com";
const LABEL = { project: "New project enquiry", audit: "Website audit request", call: "New call booking" } as const;

// Emails every website lead to the DFE inbox (free FormSubmit relay; activated once from that inbox).
export async function emailLead(l: LeadInput): Promise<boolean> {
  try {
    const body: Record<string, string> = {
      _subject: `${LABEL[l.source]}: ${l.name || "Website visitor"}${l.when ? " · " + l.when : ""}`,
      _template: "table", _captcha: "false",
      Type: LABEL[l.source], Name: l.name || "", Phone: l.phone || "", Email: l.email || "",
      Business: l.business || "", City: l.city || "", Needs: (l.needs || []).join(", "),
      "Preferred time": l.when || "", Stage: l.stage || "", Website: l.website || "",
      Message: l.message || "", Page: l.page || "", "Open admin": "https://dfetechnology.in/admin/",
    };
    if (l.email) body._replyto = l.email;
    Object.keys(body).forEach((k) => { if (!body[k]) delete body[k]; });
    const r = await fetch(`https://formsubmit.co/ajax/${NOTIFY_EMAIL}`, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(body) });
    return r.ok;
  } catch { return false; }
}

// Saves to the admin panel (Firestore) and emails the inbox. Resolves true if either worked.
export async function submitLead(l: LeadInput): Promise<boolean> {
  const [a, b] = await Promise.all([saveLead(l), emailLead(l)]);
  return a || b;
}

export async function saveLead(l: LeadInput): Promise<boolean> {
  if (!firebaseReady()) return false;
  try {
    const { initializeApp, getApps } = await import("firebase/app");
    const { getFirestore, collection, addDoc, serverTimestamp } = await import("firebase/firestore/lite");
    const app = getApps()[0] || initializeApp(firebaseConfig);
    const clip = (s?: string, n = 500) => (s || "").slice(0, n);
    await addDoc(collection(getFirestore(app), "leads"), {
      source: l.source, name: clip(l.name, 100), phone: clip(l.phone, 30), email: clip(l.email, 120), business: clip(l.business, 120),
      city: clip(l.city, 80), needs: (l.needs || []).slice(0, 8).map((n) => clip(n, 40)), stage: clip(l.stage, 60),
      when: clip(l.when, 60), message: clip(l.message, 2000), website: clip(l.website, 300), page: clip(l.page, 200),
      status: "new", createdAt: serverTimestamp(),
    });
    return true;
  } catch (e) { console.warn("Lead not saved", e); return false; }
}
