/* The group's server, for the tools that run on it (AI-based triage): reachable from KI's network alone. Shared by
   index.html (which shows those tools only while the server answers) and triage.html (which says the tool is only on
   KI's network when it doesn't). Browsers don't let a public page see a private network's error, so "reachable" is
   a request that either succeeds or doesn't within waitMs. Outside KI the server's name doesn't resolve, so nothing
   is asked; on KI's network Chrome (142 and later) may ask the visitor once to let the site reach their local
   network. */
const GROUP_SERVER = {
  // HTTPS, with a certificate browsers trust; empty until the server serves the tools (then nothing is asked and
  // the server counts as unreachable)
  address: "",                    // e.g. "https://grp-lapidus-trauma.kh.sll.se"
  check: "/health",               // any HTTPS answer from here counts (no CORS needed: no-cors)
  waitMs: 4000,                   // how long to wait for it
};

// The address a tool on the server has ("/triage/" → "https://…/triage/"); "" while no server is set
function groupServerURL(path) {
  const base = GROUP_SERVER.address.replace(/\/+$/, "");
  return base ? base + path : "";
}

// Whether the server answers: a promise of true or false, asked anew each call
async function groupServerReachable() {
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
