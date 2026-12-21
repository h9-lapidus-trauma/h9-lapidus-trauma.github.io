/* The group's server, for the tools that run on it (AI-based triage): reachable from Region Stockholm's hospital
   network alone (all of Stockholm's hospitals, KI's too). Shared by
   index.html (which shows those tools only while the server answers) and triage.html (which says the tool is only on
   the hospital network when it doesn't). Browsers don't let a public page see a private network's error, so "reachable" is
   a request that either succeeds or doesn't within waitMs. Outside KI the server's name doesn't resolve, so nothing
   is asked; on the hospital network Chrome (142 and later) may ask the visitor once to let the site reach their local
   network. */
const GROUP_SERVER = {
  // HTTPS, with a certificate browsers trust; empty until the server serves the tools (then nothing is asked and
  // the server counts as unreachable)
  address: "",                    // e.g. "https://grp-lapidus-trauma.kh.sll.se"
  check: "/health",               // any HTTPS answer from here counts (no CORS needed: no-cors)
  waitMs: 4000,                   // how long to wait for it
  // Simulate being on the hospital network, so the pages can be tried as they are there: set by GRP Lapidus Trauma's
  // preview of this Mac's copy (its Simulate hospital network switch, put into every page it serves) and nowhere
  // else, never on the published site; the server's tools then open their demo
  simulated: window.groupServerSimulated === true,
};

// Where a tool on the server is opened: its address there ("/triage/" → "https://…/triage/"), or while simulated its
// demo page on this site (demo, e.g. "classifier.html"); "" while no server is set
function groupToolURL(path, demo) {
  return GROUP_SERVER.simulated ? demo : groupServerURL(path);
}

// The address a path on the server has ("/decision" → "https://…/decision"); "" while no server is set
function groupServerURL(path) {
  const base = GROUP_SERVER.address.replace(/\/+$/, "");
  return base ? base + path : "";
}

// Whether the server answers: a promise of true or false, asked anew each call
async function groupServerReachable() {
  if (GROUP_SERVER.simulated) return true;
  if (!GROUP_SERVER.address) return false;
  const stop = new AbortController();
  const timer = setTimeout(() => stop.abort(), GROUP_SERVER.waitMs);
  try {
    await fetch(groupServerURL(GROUP_SERVER.check),
                { mode: "no-cors", cache: "no-store", credentials: "omit", signal: stop.signal });
    return true;
  } catch {
    return false;
  } finally {
    clearTimeout(timer);
  }
}

// The language an address asks for (?lang=sv or ?lang=en: a bookmark or a link to a page in that language), kept as
// this browser's choice for every page (site-lang, as the language switch keeps it); null when it asks for none
// (the user's request, 2026-12-21)
function siteLangFromAddress() {
  const asked = new URLSearchParams(location.search).get("lang");
  if (asked !== "en" && asked !== "sv") return null;
  try { localStorage.setItem("site-lang", asked); } catch { /* blocked */ }
  return asked;
}
// The address made to say the language chosen with the switch, so a bookmark or a shared link keeps it (the page
// not loaded again)
function siteLangToAddress(lang) {
  try {
    const url = new URL(location.href);
    url.searchParams.set("lang", lang);
    history.replaceState(history.state, "", url);
  } catch { /* an address that can't be changed: the choice is still kept */ }
}
