"""Shared chrome, CSS, bespoke SVG emblem, navigation, and Ctrl+K search modal."""

from __future__ import annotations

from html import escape

REV = "7b750f2e1a152a780f96cd788508a14fd1b29965"
REV_SHORT = REV[:8]
AUDIT_DATE = "2026-12-14"
UPSTREAM_REPO = "https://github.com/vllm-project/vllm-omni"
DESIGN_REPO = "https://github.com/amy-why-3459/vllm-omni-duplex-design"

CSP_META = (
    '<meta http-equiv="Content-Security-Policy" '
    'content="default-src \'none\'; script-src \'unsafe-inline\'; '
    'style-src \'unsafe-inline\'; img-src data:; base-uri \'none\'; form-action \'none\'">'
)


def gh_commit(sha: str = REV) -> str:
    return f"{UPSTREAM_REPO}/commit/{sha}"


def gh_blob(path: str, label: str | None = None, sha: str = REV) -> str:
    url = f"{UPSTREAM_REPO}/blob/{sha}/{path}"
    text = label if label is not None else path
    return f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{escape(text)}</a>'


def gh_url(path: str, sha: str = REV) -> str:
    return f"{UPSTREAM_REPO}/blob/{sha}/{path}"


LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 64 64" aria-hidden="true">
  <defs>
    <linearGradient id="omni-g1" x1="8%" y1="88%" x2="92%" y2="12%">
      <stop offset="0%" stop-color="#112d35"/>
      <stop offset="52%" stop-color="#087b70"/>
      <stop offset="100%" stop-color="#2ca8c8"/>
    </linearGradient>
    <linearGradient id="omni-g2" x1="0%" y1="15%" x2="100%" y2="85%">
      <stop offset="0%" stop-color="#078573"/>
      <stop offset="100%" stop-color="#6c5ce7"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="60" height="60" rx="15" fill="#ffffff" stroke="#d5e5e4" stroke-width="2"/>
  <path d="M12 24 C20 12, 31 12, 39 24 S50 36, 52 24" fill="none" stroke="url(#omni-g1)" stroke-width="3.6" stroke-linecap="round"/>
  <path d="M47 19 L53 24 L47 29" fill="none" stroke="#087b70" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M52 40 C44 52, 33 52, 25 40 S14 28, 12 40" fill="none" stroke="url(#omni-g2)" stroke-width="3.6" stroke-linecap="round"/>
  <path d="M17 35 L11 40 L17 45" fill="none" stroke="#6c5ce7" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="32" cy="32" r="4.2" fill="#112d35"/>
  <circle cx="32" cy="32" r="1.7" fill="#6ee7d4"/>
</svg>"""


ICON_BANK_SVG = """<svg class="u-bank" aria-hidden="true" width="0" height="0"><defs>
  <symbol id="u-caret" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></symbol>
  <symbol id="u-api" viewBox="0 0 24 24"><path d="m8 6-6 6 6 6M16 6l6 6-6 6m-3-15-2 18"/></symbol>
  <symbol id="u-audit" viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="18" rx="3"/><rect x="9" y="2" width="6" height="4" rx="1.5" fill="white"/><path d="m8 13 3 3 5-6"/></symbol>
  <symbol id="u-decision" viewBox="0 0 24 24"><path d="M5 18V6m0 11a10 10 0 0 1 10-10h4m-4-4 4 4-4 4M2 9l3-3 3 3"/><circle cx="5" cy="19" r="2"/></symbol>
  <symbol id="u-spark" viewBox="0 0 24 24"><path d="M10 3.5c.8 5.9 2.6 7.7 8.5 8.5-5.9.8-7.7 2.6-8.5 8.5C9.2 14.6 7.4 12.8 1.5 12 7.4 11.2 9.2 9.4 10 3.5Z"/><path d="M19.5 2v5M17 4.5h5M19.5 17v4M17.5 19h4"/></symbol>
  <symbol id="u-github" viewBox="0 0 24 24"><path fill="currentColor" stroke="none" d="M12 1.5a10.8 10.8 0 0 0-3.4 21.05c.55.1.74-.24.74-.52v-2.01c-3.04.68-3.68-1.28-3.68-1.28-.49-1.25-1.21-1.58-1.21-1.58-.99-.69.08-.67.08-.67 1.1.08 1.68 1.12 1.68 1.12.98 1.67 2.57 1.19 3.2.91.1-.7.38-1.19.69-1.47-2.44-.28-5-1.21-5-5.42 0-1.2.42-2.18 1.12-2.95-.1-.28-.48-1.39.12-2.9 0 0 .91-.29 3 1.12a10.61 10.61 0 0 1 5.46 0c2.08-1.41 2.99-1.12 2.99-1.12.6 1.51.23 2.62.12 2.9.7.77 1.12 1.75 1.12 2.95 0 4.22-2.56 5.14-5.01 5.41.4.34.74 1 .74 2.03v2.96c0 .29.2.62.75.52A10.8 10.8 0 0 0 12 1.5Z"/></symbol>
  <symbol id="u-dismiss" viewBox="0 0 24 24"><path d="m6 6 12 12M6 18 18 6"/></symbol>
  <symbol id="u-arrow" viewBox="0 0 24 24"><path d="M4 12h16m-6-6 6 6-6 6"/></symbol>
  <symbol id="u-up" viewBox="0 0 24 24"><path d="M6 18 18 6M6 6h12v12"/></symbol>
  <symbol id="u-check" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.3"/><path d="m8 12 2.7 2.7L16.5 9"/></symbol>
  <symbol id="u-layers" viewBox="0 0 24 24"><path d="m12 2 10 5-10 5L2 7ZM2 12l10 5 10-5M2 17l10 5 10-5"/></symbol>
  <symbol id="u-search" viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.8"/><path d="m16 16 5 5"/></symbol>
</defs></svg>"""


WEAVE_SVG = """<svg class="u-weave" aria-hidden="true" viewBox="0 0 880 138" preserveAspectRatio="none" fill="none"><defs>
<linearGradient id="u-ink"><stop stop-color="#6dd6c4" stop-opacity="0"/><stop offset=".24" stop-color="#5bbcaf" stop-opacity=".36"/><stop offset=".53" stop-color="#28baa9" stop-opacity=".58"/><stop offset=".72" stop-color="#69b8cd" stop-opacity=".44"/><stop offset="1" stop-color="#a7b7f2" stop-opacity="0"/></linearGradient>
</defs><g stroke="url(#u-ink)" stroke-width=".86">
<path d="M0 97.0 C128 166.0 200 -20.0 335 62.0 S535 59.0 639 35.0 S760 118.0 880 57.0"/>
<path d="M0 93.4 C128 159.6 200 -8.5 335 64.5 S535 51.6 639 37.1 S760 110.3 880 60.8"/>
<path d="M0 89.7 C128 153.3 200 2.9 335 66.9 S535 44.3 639 39.2 S760 102.5 880 64.6"/>
<path d="M0 86.1 C128 146.9 200 14.4 335 69.4 S535 36.9 639 41.3 S760 94.8 880 68.5"/>
<path d="M0 82.5 C128 140.5 200 25.8 335 71.8 S535 29.5 639 43.4 S760 87.1 880 72.3"/>
<path d="M0 78.8 C128 134.2 200 37.3 335 74.3 S535 22.2 639 45.5 S760 79.4 880 76.1"/>
<path d="M0 75.2 C128 127.8 200 48.7 335 76.7 S535 14.8 639 47.5 S760 71.6 880 79.9"/>
<path d="M0 71.5 C128 121.5 200 60.2 335 79.2 S535 7.5 639 49.6 S760 63.9 880 83.7"/>
<path d="M0 67.9 C128 115.1 200 71.6 335 81.6 S535 0.1 639 51.7 S760 56.2 880 87.5"/>
<path d="M0 64.3 C128 108.7 200 83.1 335 84.1 S535 -7.3 639 53.8 S760 48.5 880 91.4"/>
<path d="M0 60.6 C128 102.4 200 94.5 335 86.5 S535 -14.6 639 55.9 S760 40.7 880 95.2"/>
<path d="M0 57.0 C128 96.0 200 106.0 335 89.0 S535 -22.0 639 58.0 S760 33.0 880 99.0"/>
</g></svg>"""


SHARED_CSS = """
:root {
  color-scheme: light;
  --paper: #fff;
  --ground: #f3f7f8;
  --surface: #f6f9fa;
  --ink: #112d35;
  --muted: #5b707a;
  --green: #08695f;
  --edge: #dce7e8;
  --line: #dce7e8;
  --accent: #078573;
  --s-shadow: 0 5px 16px rgba(34,59,69,.035), 0 1px 3px rgba(34,59,69,.025);
  --u-font: "Inter","Segoe UI Variable","Segoe UI","PingFang SC","Microsoft YaHei UI","Microsoft YaHei",sans-serif;
  --mono: ui-monospace,"SFMono-Regular",Menlo,Consolas,monospace;
  --wrap: min(1264px, calc(100% - clamp(48px, 8vw, 136px)));
}
*, *::before, *::after { box-sizing: border-box; }
html { scroll-padding-top: var(--masthead-height, 80px); }
body[data-screen] {
  margin: 0;
  font: 15px/1.65 var(--u-font);
  -webkit-font-smoothing: antialiased;
  color: var(--ink);
  background: radial-gradient(ellipse 55% 330px at 59% 0, #e2f5f1aa, transparent), linear-gradient(#f9fbfc 0, #f3f7f8 490px);
  background-repeat: no-repeat;
  background-color: #f3f7f8;
}
body[data-screen] main { width: var(--wrap); max-width: none; margin: 0 auto; position: relative; padding: 0 0 48px; isolation: isolate; }
h1, h2, h3, h4, p, figure { margin: 0; }
a { color: var(--green); text-underline-offset: 3px; }
button { cursor: pointer; font: inherit; }
code, .mono { font: .9em var(--mono); background: #edf4f4; color: #134248; padding: 1px 5px; border-radius: 5px; overflow-wrap: anywhere; }
pre { margin: 12px 0 0; padding: 13px 16px; border-radius: 12px; background: #102a30; color: #dff2ef; overflow-x: auto; font: 13px/1.6 var(--mono); }
pre code { background: none; color: inherit; padding: 0; font-size: inherit; }
.u-bank { position: absolute; pointer-events: none; }
.u-icon { display: block; flex: none; width: 19px; height: 19px; }

/* Masthead */
.u-mast.masthead { position: sticky; top: 0; z-index: 12; border-bottom: 1px solid #dfe9ea; background: rgba(255,255,255,.97); backdrop-filter: blur(8px); color: var(--ink); margin: 0; padding: 0; }
.u-inner, .u-ops, .u-brand, .u-mast nav, .u-mast nav :is(a,summary), .u-ask, .u-gh, .u-top, .u-top strong, .u-note, .u-field, .u-option { display: flex; align-items: center; }
.u-inner { width: var(--wrap); margin: auto; min-height: 70px; gap: clamp(22px, 3.6vw, 60px); }
.u-mast .u-brand { font: 740 20px/1.1 var(--u-font); letter-spacing: -.6px; color: #102c32; text-decoration: none; gap: 9px; white-space: nowrap; }
.u-brand svg { width: 38px; height: 38px; flex: none; }
.u-mast nav { gap: 5px; position: static; padding: 0; background: none; margin: 0; flex-wrap: nowrap; min-width: 0; }
.u-mast nav :is(a,summary) { font: 520 14px/1.6 var(--u-font); padding: 8px clamp(10px, 1.05vw, 16px); border: none; background: none; white-space: nowrap; border-radius: 11px; color: #526572; text-decoration: none; transition: background .18s, color .18s; }
.u-mast nav :is(a,summary):is(:hover,:focus-visible) { background: #f2f7f8; color: #153f43; }
.u-mast nav :is(a,summary)[aria-current] { color: #006d5e; background: #e1f5ef; font-weight: 680; }
.u-ops { margin-left: auto; gap: 14px; }
.u-mast .u-ask, .u-mast .u-gh { border: 0; cursor: pointer; margin: 0; justify-content: center; text-decoration: none; }
.u-mast .u-ask { background: #f8fafb; border: 1px solid #dce6e8; color: #405963; gap: 9px; border-radius: 11px; font: 500 13px/1.45 var(--u-font); padding: 7px 9px 7px 12px; white-space: nowrap; }
.u-ask .u-icon, .u-top strong .u-icon { color: #008575; }
.u-mast .u-ask:hover, .u-mast .u-gh:hover { background: #ecf6f3; color: #08776b; }
.u-ask kbd { background: #fff; padding: 1px 5px; border: 1px solid #dfe7e9; border-radius: 5px; color: #6d7e87; font: 500 11px/1.45 var(--u-font); margin-left: 8px; }
.u-mast .u-gh { background: transparent; color: #294049; padding: 5px 3px; border-radius: 10px; }
.u-gh .u-icon { width: 23px; height: 23px; }
.u-weave { position: absolute; top: 1px; left: 24%; width: 57%; height: 128px; z-index: -1; opacity: .86; pointer-events: none; }

/* Dropdown */
.u-mast nav .u-group { position: relative; padding: 0; border: 0; margin: 0; background: none; }
.u-mast nav .u-group summary { gap: 7px; list-style: none; cursor: pointer; justify-content: center; user-select: none; }
.u-mast .u-group summary::-webkit-details-marker { display: none; }
.u-mast .u-group summary svg { width: 15px; height: 15px; stroke-width: 2; }
.u-mast nav .u-group[open] summary, .u-mast nav .u-active summary { background: #e1f5ef; color: #006d5e; font-weight: 680; }
.u-mast .u-group[open] summary svg { transform: rotate(180deg); }
.u-mast nav .u-children { position: absolute; top: calc(100% + 10px); left: 0; padding: 7px; width: min(320px, calc(100vw - 30px)); border-radius: 17px; border: 1px solid #dce8e9; background: white; box-shadow: 0 12px 40px #173e4620, 0 2px 6px #20424a0a; display: grid; gap: 3px; text-align: left; }
.u-mast nav .u-children a { width: 100%; display: flex; gap: 12px; padding: 11px 12px; justify-content: flex-start; white-space: normal; line-height: 1.4; font-size: 14px; text-decoration: none; border-radius: 11px; }
.u-mast nav .u-children a[aria-current] { background: #ebf8f4; color: #006458; }
.u-mast nav .u-children a:hover, .u-mast nav .u-children a:focus-visible { background: #f0f6f7; }
.u-mast .u-children a > svg:first-child { width: 34px; height: 34px; padding: 7px; border-radius: 10px; color: #087d70; background: #e2f4ee; flex-shrink: 0; }
.u-mast .u-children a:nth-child(2) > svg:first-child { background: #e8effc; color: #4a63a8; }
.u-mast .u-children a:nth-child(3) > svg:first-child { background: #fff0df; color: #ae622d; }
.u-mast .u-children a:nth-child(4) > svg:first-child { background: #f2ecfc; color: #6747a6; }
.u-mast .u-children a > svg:last-child { margin-left: auto; width: 17px; height: 17px; color: #088271; }
.u-children b { display: block; font-weight: 660; color: #13353b; }
.u-children a[aria-current] b { color: #006458; }
.u-children small { display: block; font-weight: 400; color: #5b727c; font-size: 12px; margin-top: 2px; }

/* Page Intro & Shared Blocks */
main > div.intro, main > .page-intro { display: flex; align-items: center; justify-content: space-between; gap: 18px; flex-wrap: wrap; margin: 0; min-height: 124px; padding: 24px 0 22px; }
body[data-screen] main h1 { font: 740 clamp(28px, 2.7vw, 38px)/1.25 var(--u-font); letter-spacing: -.035em; color: #102c35; margin: 0; }
main > .intro .u-sub, main > .page-intro .overview-path { margin: 8px 0 0; color: var(--muted); font-size: 14px; line-height: 1.6; max-width: 780px; }
main :is(.page-intro, .intro) :is(.baseline, .meta) { display: flex; flex-wrap: wrap; align-items: center; font-size: 13px; gap: 4px 8px; padding: 7px 12px; background: #ffffffeb; border: 1px solid #e0e9eb; color: #536b76; border-radius: 11px; margin: 0; }
main :is(.page-intro, .intro) :is(.baseline, .meta) a { color: var(--green); font-weight: 600; text-decoration: none; }
main :is(.page-intro, .intro) :is(.baseline, .meta) a:hover { text-decoration: underline; }
main > .baseline { font-size: 13px; margin: 0 0 12px; color: var(--muted); }
main > .baseline a { color: var(--green); text-decoration: none; font-weight: 560; }
main > .baseline a:hover { text-decoration: underline; }

main .chart-nav, main .jump-links { display: flex; padding: 7px; gap: 5px; align-items: center; flex-wrap: wrap; margin: 0 0 20px; background: #fff; border-radius: 16px; border: 1px solid #e1e9eb; box-shadow: var(--s-shadow); }
main .chart-nav a, main .jump-links a, main .chart-links a, main .chart-nav button { display: inline-flex; justify-content: center; align-items: center; font-size: 14px; font-family: var(--u-font); line-height: 1.4; border: none; background: #f2f7f8; padding: 9px 14px; color: #2d565b; font-weight: 560; border-radius: 10px; text-decoration: none; transition: background .15s, color .15s; }
main .chart-nav a, main .jump-links a { flex: auto; background: none; }
main .chart-nav a:hover, main .jump-links a:hover, main .chart-links a:hover, main .chart-nav button:hover { background: #e0f5ee; color: #08645a; }
main .chart-nav button { background: #ecf5f3; color: #006759; }
.chart-links { display: flex; flex-wrap: wrap; gap: 8px; }

main .panel, main .issue, main .chart { border: 1px solid #dfe9eb; border-radius: 18px; background: #fff; box-shadow: var(--s-shadow); min-width: 0; }
main .panel { padding: 22px 24px; }
main > section + section { margin-top: 22px; }
section, .issue, .panel, .chart { scroll-margin-top: 84px; }
main .panel:target, main .issue:target, main .chart:target { border-color: #2aa897; box-shadow: 0 0 0 3px #20bba724; }
main .panel h2, .section-title { font-size: 20px; letter-spacing: -.025em; color: #102f37; margin-bottom: 10px; }
main .panel h3 { font-size: 16px; color: #133b42; margin: 14px 0 6px; }
main .panel p { font-size: 14.5px; line-height: 1.75; color: #2d4952; }
main .panel p + *, main .panel .table-scroll + p, main .panel .chart-links + p { margin-top: 10px; }

.table-scroll { overflow-x: auto; margin-top: 10px; }
table { border-collapse: collapse; width: 100%; text-align: left; font-size: 14px; }
th, td { border-bottom: 1px solid #e4edef; padding: 9px 11px; vertical-align: top; line-height: 1.55; }
thead th { background: #f1f6f7; color: #22444b; font-weight: 650; white-space: nowrap; }
tbody tr:last-child > * { border-bottom: 0; }
tbody tr:hover { background: #f9fcfc; }
table.wide { min-width: 680px; }

.badge { display: inline-flex; align-items: center; padding: 2px 8px; border-radius: 7px; font-size: 12px; font-weight: 620; white-space: nowrap; }
.badge-teal { background: #dff4ee; color: #075f52; }
.badge-blue { background: #e6f0fc; color: #245282; }
.badge-amber { background: #fff0da; color: #8c4d14; }
.badge-purple { background: #f1eafc; color: #5b3b8c; }
.badge-rose { background: #fde8e4; color: #9c2d1f; }
.badge-gray { background: #edf2f4; color: #4c626c; }

.top-link { margin-top: 22px; text-align: right; font-size: 13.5px; color: var(--muted); }
.top-link a { text-decoration: none; font-weight: 560; }
.top-link a:hover { text-decoration: underline; }
.evidence-links, .sources { margin-top: 10px; font-size: 13px; color: var(--muted); display: flex; flex-wrap: wrap; gap: 4px 10px; align-items: center; }
.evidence-links a, .sources a { text-decoration: none; }
.evidence-links a:hover, .sources a:hover { text-decoration: underline; }

body[data-screen] :focus-visible { outline: 3px solid #16a592; outline-offset: 2px; }

/* Search Dialog */
#u-dialog { width: min(650px, calc(100vw - 28px)); max-width: 100%; padding: 0; border: 1px solid #e1e8ea; border-radius: 22px; box-shadow: 0 22px 85px #082d3e33; background: white; color: var(--ink); margin: clamp(22px, 11vh, 120px) auto 16px; max-height: 82dvh; font: 15px/1.6 var(--u-font); }
#u-dialog:not([open]) { display: none; }
#u-dialog::backdrop { background: rgba(13,34,44,.34); backdrop-filter: blur(5px); }
body:has(#u-dialog[open]) { overflow: hidden; }
.u-box { padding: 20px 22px 16px; display: flex; flex-direction: column; max-height: 80dvh; }
.u-top, .u-note { justify-content: space-between; gap: 10px; }
.u-top strong { font-size: 17px; gap: 9px; color: var(--ink); line-height: 1.5; }
#u-close, #u-dialog .u-option { cursor: pointer; font: inherit; background: none; color: var(--ink); border: none; white-space: normal; }
#u-close { padding: 6px; border-radius: 9px; }
.u-field { border: 1px solid #bed7d3; border-radius: 13px; background: #f6faf9; color: var(--muted); padding: 0 14px; gap: 12px; margin: 16px 0 9px; flex: none; }
.u-field:focus-within { box-shadow: 0 0 0 3px #0aa68b15; border-color: #299d89; }
#u-input { width: 100%; min-width: 0; font: inherit; color: var(--ink); border: 0; outline: none; background: none; padding: 11px 0; }
#u-results { min-height: 80px; padding: 0 2px 5px; overflow: auto; overscroll-behavior: contain; }
#u-results small { font-size: 12px; display: block; color: var(--muted); margin: 10px 5px 6px; }
#u-dialog .u-option { width: 100%; display: flex; font-size: 14px; padding: 10px 11px; gap: 12px; justify-content: space-between; text-align: left; text-decoration: none; border-radius: 10px; }
#u-dialog .u-option span { flex: 1; }
#u-dialog .u-option .u-icon { width: 17px; height: 17px; color: #608181; flex: none; }
#u-dialog .u-option:is(:hover,:focus-visible), #u-close:hover { background: #eaf7f3; color: #006859; }
#u-dialog .u-answer { border-radius: 13px; background: #eff8f5; border: 1px solid #d8eee8; margin: 8px 0 12px; padding: 13px 15px; }
#u-dialog .u-answer b { font-size: 15px; color: #095a50; }
#u-dialog .u-answer p { margin: 5px 0 7px; font-size: 14px; line-height: 1.72; color: #28484c; }
#u-dialog .u-answer a { font-size: 13px; color: #07695d; font-weight: 600; }
.u-note { font-size: 12px; border-top: 1px solid #e0e9ea; padding-top: 11px; color: var(--muted); margin-top: 6px; }

@media (max-width: 1120px) {
  :root { --wrap: calc(100% - 48px); }
  .u-inner { gap: 20px; }
  .u-ask kbd { display: none; }
}
@media (max-width: 900px) {
  .u-ask span { display: none; }
  .u-mast .u-ask { padding: 7px; }
}
@media (max-width: 760px) {
  :root { --wrap: calc(100% - 28px); }
  .u-inner { display: grid; grid-template-columns: auto 1fr; gap: 8px 12px; padding: 10px 0; min-height: auto; }
  .u-mast nav { grid-row: 2; grid-column: 1 / -1; display: flex; justify-content: space-between; gap: 4px; }
  .u-mast nav :is(a,summary) { justify-content: center; flex: 1 1 auto; font-size: 13px; padding: 7px 6px; }
  .u-mast .u-brand { font-size: 18px; }
  .u-brand svg { width: 34px; height: 34px; }
  .u-ask span { display: inline; }
  .u-mast .u-ask { padding: 6px 10px; font-size: 12px; }
  main > div.intro, main > .page-intro { padding: 18px 0 16px; min-height: auto; align-items: flex-start; flex-direction: column; }
  main .panel { padding: 16px; }
  .u-note span { display: none; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { scroll-behavior: auto !important; animation-duration: .01ms !important; transition-duration: .01ms !important; }
}
@media print {
  .u-mast, .u-weave, #u-dialog { display: none !important; }
  body[data-screen] { background: white; }
  body[data-screen] main { width: 100%; padding: 0; }
}
"""


def _nav_icon(symbol: str) -> str:
    return (
        '<svg class="u-icon" width="20" height="20" viewBox="0 0 24 24" '
        'fill="none" stroke="currentColor" stroke-width="1.8" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        f'<use href="#{symbol}"/></svg>'
    )


def render_masthead(screen: str) -> str:
    in_arch = screen in {"index", "interfaces", "problems", "decision"}
    group_cls = "u-group u-active" if in_arch else "u-group"

    def child_link(href: str, key: str, icon: str, title: str, desc: str) -> str:
        cur = ' aria-current="page"' if screen == key else ""
        check = _nav_icon("u-check") if screen == key else ""
        return (
            f'<a href="{href}"{cur}>{_nav_icon(icon)}'
            f"<span><b>{title}</b><small>{desc}</small></span>{check}</a>"
        )

    models_cur = ' aria-current="page"' if screen == "models" else ""

    return f"""{ICON_BANK_SVG}
<header class="masthead u-mast">
  <div class="u-inner">
    <a class="u-brand" href="./index.html" aria-label="vLLM-Omni 全双工架构全景">{LOGO_SVG}<span>vLLM-Omni Duplex</span></a>
    <nav aria-label="站点导航">
      <details class="{group_cls}">
        <summary>系统架构{_nav_icon("u-caret")}</summary>
        <div class="u-children">
          {child_link("./index.html", "index", "u-layers", "架构全景", "模块职责、依赖与交互式调用时序")}
          {child_link("./interfaces.html", "interfaces", "u-api", "接口契约", "三层协议、DuplexFence、插件 SPI 与错误码")}
          {child_link("./problems.html", "problems", "u-audit", "架构评审", "P1–P8 工程风险、代码证据与契约漂移")}
          {child_link("./decision.html", "decision", "u-decision", "架构决策", "原生驻留 vs 托管轮次、双栈收敛与演进路线")}
        </div>
      </details>
      <a href="./models.html"{models_cur}>模型对照</a>
    </nav>
    <div class="u-ops">
      <button class="u-ask" type="button" data-ask="" aria-label="搜索或提问" aria-haspopup="dialog">{_nav_icon("u-spark")}<span>搜索或提问</span><kbd>Ctrl K</kbd></button>
      <a class="u-gh" href="{DESIGN_REPO}" target="_blank" rel="noopener noreferrer" aria-label="GitHub 仓库" title="设计图集仓库">{_nav_icon("u-github")}</a>
    </div>
  </div>
</header>"""


SEARCH_DIALOG_HTML = f"""<dialog id="u-dialog" aria-labelledby="u-title">
  <div class="u-box">
    <div class="u-top"><strong id="u-title">{_nav_icon("u-spark")}询问 vLLM-Omni 全双工图集</strong><button type="button" id="u-close" aria-label="关闭">{_nav_icon("u-dismiss")}</button></div>
    <label class="u-field">{_nav_icon("u-search")}<input type="search" id="u-input" autofocus placeholder="输入问题、组件、模型或评审编号（如 P1、K25、RoPE、Qwen3）…" aria-label="搜索图集或提问" autocomplete="off"></label>
    <div id="u-results" aria-live="polite"></div>
    <div class="u-note">本地检索 · 基于 vllm-omni <code>{REV_SHORT}</code> 实测源码回答<span>Esc 关闭</span></div>
  </div>
</dialog>
<script>(() => {{
  'use strict';
  const modal = document.getElementById('u-dialog');
  const masthead = document.querySelector('.masthead');
  if (masthead) {{
    const syncMast = () => document.documentElement.style.setProperty('--masthead-height', masthead.offsetHeight + 'px');
    syncMast();
    if (window.ResizeObserver) new ResizeObserver(syncMast).observe(masthead);
  }}
  const group = document.querySelector('.u-mast .u-group');
  const topic = group.querySelector('summary');
  const groupLinks = [...group.querySelectorAll('a')];
  document.addEventListener('click', event => {{
    if (group.open && (!group.contains(event.target) || event.target.closest('a'))) group.open = false;
  }});
  document.addEventListener('focusin', event => {{
    if (group.open && !group.contains(event.target)) group.open = false;
  }});
  group.addEventListener('keydown', event => {{
    if (event.key === 'Escape' && group.open) {{ event.preventDefault(); group.open = false; topic.focus(); return; }}
    if (!['ArrowDown', 'ArrowUp'].includes(event.key)) return;
    event.preventDefault();
    group.open = true;
    const at = groupLinks.indexOf(document.activeElement), n = groupLinks.length;
    groupLinks[event.key === 'ArrowDown' ? (at + 1) % n : (at < 0 ? n - 1 : (at + n - 1) % n)].focus();
  }});

  const input = document.getElementById('u-input');
  const list = document.getElementById('u-results');
  const topics = [
    'MiniCPM-o 4.5 驻留打断和换 Epoch 有什么区别？',
    'Qwen3-Omni 没有原生 listen/speak 如何做全双工？',
    '为什么多 API server worker 会拒绝 7/10 模型？',
    '12 月 8 日之后 MiniCPM-o 4.5 新增了哪些优化（K25 / ActionCapture）？'
  ];
  const library = [
    {{ test: /驻留打断|打断|barge|interrupt|force_listen|epoch/, title: '驻留打断 vs 换 Epoch 恢复', text: 'MiniCPM-o 4.5 自动响应下保留同一 Stage 0 请求、epoch 与 KV，通过有序 force_listen 控制 unit 切开新旧轮次，经 Stage 0 确认后推进 model_turn_id 并重置 Talker KV；Qwen3-Omni、Venus/Sage 或控制失败回退则推进 epoch 并中止阶段请求。', href: './index.html#interfaces-03-resident-interrupt', label: '查看打断双路径时序' }},
    {{ test: /qwen|history_policy|full_history|incremental|smartturn|vad|回放校准|校准|calibration/, title: 'Qwen3-Omni 托管全双工与 4 种历史策略', text: 'Qwen3-Omni 通过 Silero VAD / SmartTurn v3.2（8s ONNX 窗口）切轮，每轮新建短生命周期请求并按 full_history（默认）/ recent / bounded_recent / incremental 重渲染权威历史；中途打断结合 playback.ack、item.truncate 与 ASR/Token-Rate（160ms 安全边际）回放校准。', href: './models.html#topic-context', label: '查看 MiniCPM vs Qwen3 对照' }},
    {{ test: /k25|kstep|talker|code2wav|vocoder|mps|h200|12月|新增|演进/, title: 'MiniCPM-o 4.5 近期核心演进（68024ea4 → 7b750f2e）', text: 'CUDA MRv2 Talker 从 K16 升级至 K25（num_speculative_tokens: 24）+ 单帧/主干 CUDA Graph + 确认 codec 账本（#12054）；Stage 2 新增 reference 路由；Thinker-only 跳过未用 llm2tts D2H；新增 allow_speech_interruption、RFC #10536 ActionCapture 与 /v1/live/sessions。', href: './models.html#minicpm-delta', label: '查看 6 项演进明细' }},
    {{ test: /rope|滑窗|sliding|window|13|占位|prefill|block_size/, title: '13 槽位增量预填与 RoPE 原地 KV 重锚', text: 'MiniCPM-o 后续 1s 纯音频精确占 13 个位置（1 末 token + </unit> + <unit> + 10 音频槽）。basic 滑窗超 8000 回落至 6000，满足页对齐时释放整块并对保留 Key 做 -delta 逆旋转；跨 epoch 本地受管副本持久交接，远端副本仅保留 10s / 32 窗口。', href: './index.html#components-06-window-kv', label: '查看 Window KV 与 RoPE 图' }},
    {{ test: /多前端|multi|worker|api_server|扩展|p1/, title: 'P1 · 多前端水平扩展受限', text: '_reject_multi_api_duplex 要求同时满足 replica_policy=least_sessions 且 supports_session_resume=False。因 7/10 模型开启断线恢复，仅 PersonaPlex / Haru / Magenta 支持多前端，且依赖静态副本组切分与无容量感知的 SO_REUSEPORT。', href: './problems.html#p1', label: '查看架构评审 P1' }},
    {{ test: /live|双栈|p2/, title: 'P2 · /v1/realtime 与 /v1/live/sessions 双栈割裂', text: 'api_server.py 在 DuplexOmni 分支提前返回，跳过了 init_live_app_state；MiniCPM-o 4.5 与 PersonaPlex 各自维护 duplex/ 与 live/ 两套流式处理器与部署 YAML。', href: './problems.html#p2', label: '查看架构评审 P2 与决策 ADR-05' }},
    {{ test: /action_capture|actioncapture|10536|rl|logprob|collect_action/, title: 'DuplexActionCapture (RFC #10536)', text: '为在策略 RL 轨迹采集提供 fp32 截断前联合 log_softmax 与每 (session, epoch, scope) 确定性 RNG；经独立旁路进入 SessionActionLedger，仅限进程内会话关闭后通过 DuplexOmni.collect_action_records 取回（Manager 终态缓存保留 300s）。', href: './index.html#components-07-input-clock-rl', label: '查看 InputClock 与 ActionCapture' }},
    {{ test: /clock|input_clock|processed|commit|ack|确认/, title: '输入时钟与 Commit 确认契约', text: 'MiniCPM 声明 supports_input_processing_ack=True，通过 input_audio_buffer.committed(processing_required=true) 与 duplex.input.processed 匹配 item_id/epoch；clock="input" 停发不补静音，按 input_index 发 input_audio_buffer.processed（超时 15s/60s，乱序缓存上限 256）。', href: './interfaces.html#ack-contracts', label: '查看四大确认契约' }},
    {{ test: /personaplex|nemotron|aura|joyai|haru|magenta|venus|sage|插件|10/, title: '10 族内置全双工插件生态', text: '覆盖四大范式：原生单元时钟（MiniCPM-o 4.5 / Venus / Sage）、原生帧锁步（PersonaPlex 80ms / Nemotron 80ms / Haru 134ms 单阶段 / Magenta 48kHz 立体声 40ms 单阶段）、托管轮次（Qwen3-Omni）、主动视觉交互（Aura v1/v2+Judge / JoyAI-VL）。', href: './models.html#ecosystem', label: '查看 10 族模型矩阵' }},
    {{ test: /spi|plugin|hook|capabilities|接口|错误|error|protocol/, title: '协议契约与 DuplexModelPlugin SPI', text: '三层协议包含 19 条客户端命令与 77 个内部错误码映射；DuplexModelPlugin 定义 7 个必选抽象方法 + 50+ 可选 Hook，并由 47 项 DuplexCapabilities 驱动框架分支。', href: './interfaces.html#spi', label: '查看接口契约页' }},
    {{ test: /决策|边界|目标架构|adr|路线/, title: '架构决策与演进路线', text: '围绕范式分层、驻留 vs 换 Epoch 权衡、KV 重锚 vs 历史策略、阶段拆合、双栈收口与 SPI 正交拆分给出 6 项 ADR 与分阶段路线。', href: './decision.html', label: '阅读架构决策稿' }}
  ];
  const routes = [
    ['架构全景 · 系统边界', './index.html#overall', 'overall 系统 总览 全景'],
    ['6 大核心模块图', './index.html#modules', 'entrypoints protocol engine session plugins stages'],
    ['7 大引擎组件图', './index.html#components', 'manager runner model_channel vad ledgers window_kv input_clock'],
    ['4 大架构视图与部署拓扑', './index.html#views', '状态机 拓扑 范式 minicpm pipeline'],
    ['6 条核心接口时序图', './index.html#interfaces', 'lifecycle unit interrupt qwen input_clock tools action_capture'],
    ['接口契约 · 三层协议与错误码', './interfaces.html', 'realtime duplex live spi capabilities error'],
    ['架构评审 · P1–P8 与文档漂移', './problems.html', '风险 缺陷 评审 p1 p2 p3 p4 p5 p6 p7 p8 drift'],
    ['架构决策 · 边界取舍与目标架构', './decision.html', 'adr 决策 双栈 收敛 路线'],
    ['模型对照 · MiniCPM-o 4.5 vs Qwen3-Omni', './models.html#deep-compare', 'minicpm qwen3 对照 对比'],
    ['模型对照 · 10 族插件全景矩阵', './models.html#ecosystem', 'personaplex nemotron aura joyai haru magenta venus sage']
  ];

  const mk = (p, tag, text, cls) => {{
    const el = document.createElement(tag);
    if (text) el.textContent = text;
    if (cls) el.className = cls;
    p.append(el);
    return el;
  }};
  const glyph = id => {{
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('class', 'u-icon');
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('stroke', 'currentColor');
    svg.setAttribute('stroke-width', '1.75');
    svg.setAttribute('stroke-linecap', 'round');
    svg.setAttribute('stroke-linejoin', 'round');
    svg.setAttribute('fill', 'none');
    const use = document.createElementNS(svg.namespaceURI, 'use');
    use.setAttribute('href', '#u-' + id);
    svg.append(use);
    return svg;
  }};
  function bind(link, href) {{
    link.href = href;
    link.addEventListener('click', e => {{
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      modal.close();
    }});
  }}
  function option(title, href) {{
    const el = mk(list, href ? 'a' : 'button', null, 'u-option');
    el.append(glyph(href ? 'layers' : 'spark'));
    mk(el, 'span', title);
    el.append(glyph(href ? 'up' : 'arrow'));
    if (href) bind(el, href);
    else {{
      el.type = 'button';
      el.onclick = () => {{ input.value = title; render(); input.focus(); }};
    }}
  }}
  const clean = s => s.toLowerCase().replace(/[\\s·/，。：\\-→!?！？、（）()]+/g, '');
  function render() {{
    const raw = input.value.trim(), q = clean(raw);
    list.replaceChildren();
    if (!q) {{
      mk(list, 'small', '常用问题');
      topics.forEach(t => option(t));
      mk(list, 'small', '快速跳转');
      [0, 5, 6, 7, 8].forEach(i => option(routes[i][0], routes[i][1]));
    }} else {{
      const pMatch = q.match(/^(?:架构评审|评审问题)?p([1-8])$/);
      if (pMatch) {{
        option('架构评审 · P' + pMatch[1], './problems.html#p' + pMatch[1]);
        return;
      }}
      const ans = library.find(item => item.test.test(q));
      if (ans) {{
        const box = mk(list, 'div', null, 'u-answer');
        mk(box, 'b', ans.title);
        mk(box, 'p', ans.text);
        bind(mk(box, 'a', ans.label + ' ↗'), ans.href);
      }}
      const exact = routes.filter(([name, , extra]) => clean(name + ' ' + extra).includes(q));
      if (exact.length) {{
        mk(list, 'small', '匹配的页面与视图');
        exact.slice(0, 6).forEach(([t, url]) => option(t, url));
      }} else if (!ans) {{
        mk(list, 'small', '未命中本地条目，试试这些问题');
        topics.forEach(t => option(t));
      }}
    }}
    list.scrollTop = 0;
  }}
  function open(val = '') {{
    if (document.querySelector('dialog[open]')) return;
    input.value = val;
    render();
    modal.showModal();
    input.focus();
    input.select();
  }}
  input.addEventListener('input', render);
  document.querySelectorAll('[data-ask]').forEach(btn => btn.addEventListener('click', () => open(btn.dataset.ask)));
  document.getElementById('u-close').onclick = () => modal.close();
  modal.addEventListener('click', e => {{ if (e.target === modal) modal.close(); }});
  document.addEventListener('keydown', e => {{
    if (e.isComposing) return;
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {{
      e.preventDefault();
      if (!modal.open) open(); else input.focus();
      return;
    }}
    if (!modal.open) return;
    if (e.key === 'Escape') {{ e.preventDefault(); modal.close(); return; }}
    const items = [input, ...list.querySelectorAll('a,button')];
    const idx = items.indexOf(document.activeElement);
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {{
      e.preventDefault();
      items[(idx + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length].focus();
    }}
    if (e.key === 'Enter' && idx === 0 && items.length > 1) {{
      e.preventDefault();
      items[1].click();
    }}
  }});
}})();</script>"""


def wrap_page(
    *,
    title: str,
    screen: str,
    extra_css: str,
    main_html: str,
    extra_body_html: str = "",
) -> str:
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {CSP_META}
  <title>{escape(title)}</title>
  <style>
{SHARED_CSS}
{extra_css}
  </style>
</head>
<body id="top" data-screen="{escape(screen)}">
{render_masthead(screen)}
  <main>
{WEAVE_SVG}
{main_html}
    <p class="top-link"><a href="#top">回到顶部 ↑</a></p>
  </main>
{extra_body_html}
{SEARCH_DIALOG_HTML}
</body>
</html>
"""
