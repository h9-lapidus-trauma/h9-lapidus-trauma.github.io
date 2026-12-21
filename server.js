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
  // Simulate being on the hospital network, so the pages can be tried as they are there: the switch under every page's
  // language switch (below), kept in this browser alone (localStorage); the server's tools then open their demo
  simulated: false,
};
const SIMULATE_KEY = "site-simulate-network";
try { GROUP_SERVER.simulated = localStorage.getItem(SIMULATE_KEY) === "1"; } catch { /* blocked */ }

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

/* The simulator's switch, under the language switch on every page: "Simulate hospital network", teal while on (the user's
   decision, 2026-12-21, after ?simulate in the address was tried). Changing it reloads the page, which then asks
   again (an unfinished case is kept, as on any reload). */
(function addSimulator() {
  const TEXT = { en: "Simulate hospital network", sv: "Simulera sjukhusnätet" };
  const style = document.createElement("style");
  style.textContent = `
    .simulate {
      position: absolute; top: 52px; right: 16px; z-index: 30;
      display: flex; align-items: center; gap: 8px; padding: 5px 10px 5px 6px; border: 0; border-radius: 10px;
      background: #ECECE6; color: #5E5E5E; font: inherit; font-size: .78rem; font-weight: 600; cursor: pointer;
    }
    .simulate:hover { color: #1A1A1A; }
    .simulate:focus-visible { outline: 2px solid #1F4E79; outline-offset: 2px; }
    .simulate .track {
      position: relative; flex: none; width: 26px; height: 16px; border-radius: 999px; background: #C9C9C2;
      transition: background .15s;
    }
    .simulate .track::after {
      content: ""; position: absolute; top: 2px; left: 2px; width: 12px; height: 12px; border-radius: 50%;
      background: #fff; box-shadow: 0 1px 2px rgba(0,0,0,.2); transition: transform .15s;
    }
    .simulate[aria-checked="true"] { background: #E1F1EF; color: #0B6E69; }
    .simulate[aria-checked="true"] .track { background: #0B6E69; }
    .simulate[aria-checked="true"] .track::after { transform: translateX(10px); }
    /* (narrow screens: the page's heading starts right below the language switch, so the switch goes to the left) */
    @media (max-width: 720px) { .simulate { top: 14px; right: auto; left: 16px; } }
    @media (prefers-reduced-motion: reduce) { .simulate .track, .simulate .track::after { transition: none; } }`;
  const button = document.createElement("button");
  button.type = "button";
  button.className = "simulate";
  button.setAttribute("role", "switch");
  button.setAttribute("aria-checked", String(GROUP_SERVER.simulated));
  const track = document.createElement("span");
  track.className = "track";
  track.setAttribute("aria-hidden", "true");
  const label = document.createElement("span");
  button.append(track, label);
  const language = () => {
    let lang;
    try { lang = localStorage.getItem("site-lang"); } catch { /* blocked */ }
    return TEXT[lang] ? lang : (/^sv\b/i.test(navigator.language || "") ? "sv" : "en");
  };
  const paint = () => { label.textContent = TEXT[language()]; };
  button.addEventListener("click", () => {
    try { localStorage.setItem(SIMULATE_KEY, GROUP_SERVER.simulated ? "0" : "1"); } catch { /* blocked */ }
    location.reload();
  });
  function place() {
    document.head.append(style);
    const switcher = document.querySelector(".lang-switch");
    if (switcher) switcher.after(button); else document.body.prepend(button);
    paint();
    // (the language switch's own buttons change the page's language: the label follows, after the page's handler)
    document.querySelectorAll(".lang-switch button").forEach(b => b.addEventListener("click", () => setTimeout(paint)));
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", place); else place();
})();
