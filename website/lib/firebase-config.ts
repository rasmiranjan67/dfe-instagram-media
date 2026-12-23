// Firebase web app config (safe to be public). Paste from Firebase console:
// Project settings → General → Your apps → Web app → SDK setup and configuration → Config.
export const firebaseConfig = {
  apiKey: "AIzaSyD8I4mGrjRVATTNg6htB6u5V3sGNOfwXMI",
  authDomain: "dfe-technology.firebaseapp.com",
  projectId: "dfe-technology",
  storageBucket: "dfe-technology.firebasestorage.app",
  messagingSenderId: "400371077402",
  appId: "1:400371077402:web:1a596e708f57fb0c3c5ca3",
};
export const firebaseReady = () => Boolean(firebaseConfig.apiKey && firebaseConfig.projectId);
