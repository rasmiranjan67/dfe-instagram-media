"use client";
import { firebaseConfig, firebaseReady } from "./firebase-config";

export type LeadInput = {
  source: "project" | "audit" | "call";
  name: string; phone?: string; email?: string; business?: string; city?: string;
  needs?: string[]; stage?: string; when?: string; message?: string; website?: string; page?: string;
};

import { site } from "./site";

const LABEL = { project: "New project enquiry", audit: "Website audit request", call: "New call booking" } as const;

// Emails each website lead to the DFE inbox through DFE's own Google Apps Script mailer (site.leadMailUrl).
export function emailLead(l: LeadInput): void {
  const url = (site as unknown as { leadMailUrl?: string }).leadMailUrl;
  if (!url) return;
  try {
    const f: Record<string, string> = {
      type: LABEL[l.source], name: l.name || "", phone: l.phone || "", email: l.email || "", business: l.business || "",
      city: l.city || "", needs: (l.needs || []).join(", "), when: l.when || "", stage: l.stage || "",
      website: l.website || "", message: l.message || "", page: l.page || "",
    };
    const body = new URLSearchParams(f);
    if (navigator.sendBeacon && navigator.sendBeacon(url, body)) return;
    fetch(url, { method: "POST", mode: "no-cors", body, keepalive: true }).catch(() => {});
  } catch { /* email must never block the form */ }
}

// Saves to the admin panel (Firestore) and emails the inbox. Never hangs longer than 10 s.
export async function submitLead(l: LeadInput): Promise<boolean> {
  emailLead(l);
  const timeout = new Promise<boolean>((r) => setTimeout(() => r(false), 10000));
  return Promise.race([saveLead(l), timeout]);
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
