#!/usr/bin/env node
// Rewrites the mods block in README.md with live Steam Workshop numbers.
// Usage: node scripts/update-mod-stats.mjs

import { readFile, writeFile } from "node:fs/promises";

const README_URL = new URL("../README.md", import.meta.url);
const AGENTS_URL = new URL("../AGENTS.md", import.meta.url);
const START = "<!-- MODS:START -->";
const END = "<!-- MODS:END -->";
const COLLECTION_URL =
  "https://steamcommunity.com/workshop/filedetails/?id=3794378049";
const STATS_SVG_URL = new URL("../assets/mods-stats.svg", import.meta.url);
const GREASYFORK_URL = "https://greasyfork.org/scripts/580709.json";
const INSTALLS_START = "<!-- INSTALLS:START -->";
const INSTALLS_END = "<!-- INSTALLS:END -->";
const API_URL =
  "https://api.steampowered.com/ISteamRemoteStorage/GetPublishedFileDetails/v1/?format=json";

// featured: shown as a card with thumbnail. Others are listed as links.
const MODS = [
  {
    id: "3790089095",
    name: "Better Corpse Burning",
    blurb: "Light one corpse and the whole pile follows. No gasoline needed.",
    featured: true,
  },
  {
    id: "3794379457",
    name: "Better World Map",
    blurb: "Point-of-interest labels that only reveal what you have explored.",
    featured: true,
  },
  {
    id: "3795521454",
    name: "Realistic Recipes",
    blurb: "176 recipes for the items vanilla forgot to make craftable.",
    featured: true,
  },
  { id: "3791212955", name: "All Crayons" },
  { id: "3791681525", name: "More Sheet Recipes" },
  { id: "3792437164", name: "Kentucky Occupations and Traits" },
  { id: "3793095470", name: "Metal Barrel Rain Collector" },
  { id: "3793432995", name: "Fish Guts Bait" },
  { id: "3796018564", name: "Numeric Condition" },
  { id: "3796005988", name: "Uncapped FPS" },
];

const itemUrl = (id) => `https://steamcommunity.com/sharedfiles/filedetails/?id=${id}`;
const thumbUrl = (url) =>
  `${url}?imw=200&imh=200&ima=fit&impolicy=Letterbox&imcolor=%23000000&letterbox=true`;

function compact(n) {
  if (n >= 1_000_000) return `${(n / 1_000_000).toFixed(1)}M`;
  if (n >= 100_000) return `${Math.round(n / 1000)}K`;
  if (n >= 1_000) return `${(n / 1000).toFixed(1).replace(/\.0$/, "")}K`;
  return `${n}`;
}

async function fetchStats() {
  const body = new URLSearchParams({ itemcount: String(MODS.length) });
  MODS.forEach((mod, i) => body.set(`publishedfileids[${i}]`, mod.id));

  const res = await fetch(API_URL, {
    method: "POST",
    headers: {
      "content-type": "application/x-www-form-urlencoded",
      "user-agent": "Erogz-profile-stats/1.0 (+https://github.com/Erogz/Erogz)",
    },
    body,
  });
  if (!res.ok) throw new Error(`Steam API returned HTTP ${res.status}`);

  const json = await res.json();
  const details = json?.response?.publishedfiledetails;
  if (json?.response?.result !== 1 || !Array.isArray(details)) {
    throw new Error("Steam API returned an unexpected payload");
  }

  const byId = new Map(details.map((d) => [d.publishedfileid, d]));
  return MODS.map((mod) => {
    const d = byId.get(mod.id);
    if (!d || d.result !== 1) {
      throw new Error(`No details for ${mod.name} (${mod.id}), aborting`);
    }
    // A zero would silently wipe real numbers, so treat it as a failure.
    if (!d.subscriptions || !d.views) {
      throw new Error(`Zero stats for ${mod.name} (${mod.id}), aborting`);
    }
    return {
      ...mod,
      subs: Number(d.subscriptions),
      favs: Number(d.favorited),
      views: Number(d.views),
      preview: d.preview_url,
    };
  });
}

function render(mods, eol) {
  const featured = mods.filter((m) => m.featured);
  const others = mods.filter((m) => !m.featured);
  const lines = [];

  lines.push('<p align="center">');
  lines.push(
    `  <a href="${COLLECTION_URL}"><img src="https://raw.githubusercontent.com/Erogz/Erogz/main/assets/tagline-mods.svg" width="800" alt="Small, configurable quality-of-life mods for Build 42" /></a>`,
  );
  lines.push("</p>");
  lines.push("");
  lines.push('<p align="center">');
  lines.push(
    `  <a href="${COLLECTION_URL}"><img src="https://raw.githubusercontent.com/Erogz/Erogz/main/assets/mods-stats.svg" width="100%" alt="Steam Workshop totals" /></a>`,
  );
  lines.push("</p>");
  lines.push("");
  lines.push("<table>");
  lines.push("  <tr>");
  for (const mod of featured) {
    lines.push('    <td align="center" width="33%">');
    lines.push(
      `      <a href="${itemUrl(mod.id)}"><img src="${thumbUrl(
        mod.preview,
      )}" width="210" alt="${mod.name}" /></a><br />`,
    );
    lines.push(
      `      <b><a href="${itemUrl(mod.id)}">${mod.name}</a></b><br />`,
    );
    lines.push(`      <sub>${mod.blurb}</sub><br />`);
    lines.push(`      <sub><b>${compact(mod.subs)}</b> subscribers</sub>`);
    lines.push("    </td>");
  }
  lines.push("  </tr>");
  lines.push("</table>");
  lines.push("");
  lines.push('<p align="center">');
  lines.push(
    `  <a href="${COLLECTION_URL}"><b>Browse all ${mods.length} mods →</b></a>`,
  );
  lines.push("</p>");
  lines.push("");
  lines.push('<p align="center">');
  lines.push(
    `Also on the Workshop: ${others
      .map((m) => `<a href="${itemUrl(m.id)}">${m.name}</a>`)
      .join(" · ")}`,
  );
  lines.push("</p>");
  lines.push("");
  lines.push('<p align="center">');
  lines.push(
    "<sub>Workshop numbers refresh automatically on the 1st of each month.</sub>",
  );
  lines.push("</p>");

  return lines.join(eol);
}

function renderStatsSvg(mods) {
  const totalSubs = mods.reduce((sum, m) => sum + m.subs, 0);
  const totalFavs = mods.reduce((sum, m) => sum + m.favs, 0);
  const totalViews = mods.reduce((sum, m) => sum + m.views, 0);
  const stats = [
    [String(mods.length), "MODS"],
    [`${Math.floor(totalSubs / 1000)}K+`, "SUBSCRIBERS"],
    [compact(totalFavs), "FAVORITES"],
    [compact(totalViews), "VISITS"],
  ];
  const font = "Inter,'Segoe UI',system-ui,-apple-system,sans-serif";
  const cols = stats
    .map(([value, label], i) => {
      const x = 125 + i * 250;
      return `  <text x="${x}" y="68" text-anchor="middle" fill="#ffffff" font-family="${font}" font-size="46" font-weight="800">${value}</text>
  <text x="${x}" y="96" text-anchor="middle" fill="#ffffff" font-family="${font}" font-size="13" font-weight="600" letter-spacing="2.4">${label}</text>`;
    })
    .join("\n");
  const seps = [250, 500, 750]
    .map(
      (x) =>
        `  <rect x="${x}" y="40" width="1" height="64" fill="#2dd4bf" opacity="0.2"/>`,
    )
    .join("\n");

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 140" width="1000" height="140" role="img" aria-label="${stats
    .map(([value, label]) => `${value} ${label.toLowerCase()}`)
    .join(", ")}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1220"/>
      <stop offset="1" stop-color="#0f172a"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="1000" height="140" rx="24" fill="url(#bg)"/>
  <rect x="0.5" y="0.5" width="999" height="139" rx="23.5" fill="none" stroke="#1e293b"/>
${seps}
${cols}
</svg>
`;
}

// AGENTS.md is gitignored, so in CI this is a no-op.
async function stampAgentsDate() {
  let agents;
  try {
    agents = await readFile(AGENTS_URL, "utf8");
  } catch {
    return;
  }
  const stamp = /Son istatistik çekimi: \d{4}-\d{2}-\d{2}/;
  if (!stamp.test(agents)) return;
  const now = new Date();
  const today = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, "0")}-${String(
    now.getDate(),
  ).padStart(2, "0")}`;
  const next = agents.replace(stamp, `Son istatistik çekimi: ${today}`);
  if (next !== agents) await writeFile(AGENTS_URL, next);
}

async function fetchInstalls() {
  const res = await fetch(GREASYFORK_URL, {
    headers: { "user-agent": "Erogz-profile-stats/1.0 (+https://github.com/Erogz/Erogz)" },
  });
  if (!res.ok) throw new Error(`GreasyFork HTTP ${res.status}`);
  const total = Number((await res.json()).total_installs);
  if (!Number.isFinite(total) || total <= 0) {
    throw new Error("GreasyFork returned no install count");
  }
  return total;
}

function setInstalls(readme, count) {
  const start = readme.indexOf(INSTALLS_START);
  const end = readme.indexOf(INSTALLS_END);
  if (start === -1 || end === -1 || end < start) {
    throw new Error(`Missing ${INSTALLS_START} / ${INSTALLS_END} markers in README.md`);
  }
  const line = `<sub><b>${count.toLocaleString("en-US")}</b> installs on GreasyFork</sub>`;
  return readme.slice(0, start + INSTALLS_START.length) + line + readme.slice(end);
}

async function main() {
  const readme = await readFile(README_URL, "utf8");
  const start = readme.indexOf(START);
  const end = readme.indexOf(END);
  if (start === -1 || end === -1 || end < start) {
    throw new Error(`Missing ${START} / ${END} markers in README.md`);
  }

  const mods = await fetchStats();
  await stampAgentsDate();
  await writeFile(STATS_SVG_URL, renderStatsSvg(mods));
  const eol = readme.includes("\r\n") ? "\r\n" : "\n";
  const block = render(mods, eol);
  let next =
    readme.slice(0, start + START.length) + eol + block + eol + readme.slice(end);

  let installs = null;
  try {
    installs = await fetchInstalls();
    next = setInstalls(next, installs);
  } catch (err) {
    console.warn(`Skipping install count: ${err.message}`);
  }

  if (next === readme) {
    console.log("Stats unchanged.");
    return;
  }
  await writeFile(README_URL, next);
  console.log(`Updated ${mods.length} mods (${mods.reduce((s, m) => s + m.subs, 0)} subscriptions).`);
  if (installs !== null) console.log(`GreasyFork installs: ${installs}.`);
}

main().catch((err) => {
  console.error(err.message);
  process.exitCode = 1;
});
