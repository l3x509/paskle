// Copy the web app from the repo root into www/ for the Android build. Run with: npm run sync
import { cpSync, rmSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..", "..");
const www = path.resolve(here, "..", "www");
rmSync(www, { recursive: true, force: true });
mkdirSync(www);
for (const f of ["sw.js", "manifest.webmanifest", "privacy.html", "terms.html", "delete-account.html", "data/web", "data/i18n-fr.js", "data/i18n-es.js", "data/i18n-pt.js", "icons", "fonts", "brand/paskle-logo.png", "brand/paskle-logo-dark.png", "brand/paskle-logo-header.png"]) {
  cpSync(path.join(root, f), path.join(www, f), { recursive: true });
}
// The web app page (app.html; paskleapp.com/app) is the Android app's start page, index.html.
cpSync(path.join(root, "app.html"), path.join(www, "index.html"));
cpSync(path.join(root, "config.js"), path.join(www, "config.js"));
// Only the data the app loads goes in (data/web and the translations), not the content source files.
// The app build also loads Capacitor's JavaScript (vendor/capacitor.js), which connects the page to the native
// plugins: the Back button (App), text-to-speech and the status bar. The website never loads it.
mkdirSync(path.join(www, "vendor"));
cpSync(path.resolve(here, "..", "node_modules", "@capacitor", "core", "dist", "capacitor.js"), path.join(www, "vendor", "capacitor.js"));
// Supabase's sign-in library: the page loads it only when accounts are switched on.
cpSync(path.join(root, "vendor", "supabase.js"), path.join(www, "vendor", "supabase.js"));
// In the app, the legal pages link back to the app itself, not to the website's homepage.
for (const f of ["privacy.html", "terms.html", "delete-account.html"]) {
  const p = path.join(www, f);
  writeFileSync(p, readFileSync(p, "utf8").replace('<a href="./">Paskle home</a><a href="app">Open the app</a>', '<a href="./">Back to Paskle</a>'));
}
const page = path.join(www, "index.html");
const html = readFileSync(page, "utf8");
if (!html.includes("</head>")) throw new Error("index.html has no </head>");
writeFileSync(page, html.replace("</head>", '<script src="vendor/capacitor.js"></script>\n</head>'));
console.log("Copied the web app into", www);
