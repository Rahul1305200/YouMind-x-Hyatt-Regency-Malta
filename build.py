# Builds the Hyatt Regency Malta x YouMind pages (tasks 161 + 162) from one source.
# Look: Bespoke 2.0 protocol page (E:\youmind blog page\updated-protocol\protocol.html), measured in the browser:
#   full-width white pill header (79px, 56px gutters / 20px on phones), centred two-tone H1 (52/32px, 500),
#   the 2.0 wave line, dark-teal player card, 18px-radius mint-to-white cards, uppercase gradient
#   "explore" buttons, dark gradient footer, Poppins throughout.
# Room page = the same layout on a dark background (guests scan it in bed). Spa pages = light, as 2.0.
# Output: preview pages (*.html: dummy audio, tracking swallowed) and Elementor pieces (elementor/*.html).
# Run: python build.py
import os, re, json, base64, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v2_parts import V2_CSS, V2_HTML

V2_JS = open(os.path.join(HERE, "hy-v2-player.js"), encoding="utf-8").read()
PREVIEW_PL = open(os.path.join(HERE, "preview-audio", "playlists.json"), encoding="utf-8").read()
def b64(name, mime):
    return f"data:{mime};base64," + base64.b64encode(open(os.path.join(HERE, "assets", name), "rb").read()).decode()
YM_WHITE, YM_DARK = b64("logo-white.png", "image/png"), b64("logo.png", "image/png")
HY_WHITE, HY_DARK = b64("hyatt-regency-on-dark.svg", "image/svg+xml"), b64("hyatt-regency-on-light.svg", "image/svg+xml")
YM_ARROW = ('<img class="ym-arrow" src="https://youmind.org/wp-content/plugins/youmind-custom-toolkit/assets/images/button-arrow.png" '
            'width="18" height="18" alt="" decoding="async">')

def icon(name):
    s = open(os.path.join(HERE, "assets", "icons", name + ".svg"), encoding="utf-8").read()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S).strip()
    s = re.sub(r'\s(class|width|height)="[^"]*"', "", s)
    s = s.replace('stroke-width="2"', 'stroke-width="1.6"').replace("<svg", '<svg aria-hidden="true" focusable="false"', 1)
    return re.sub(r"\s*\n\s*", " ", s)

SAFETY = ("Do not use YouMind® content if you have or suspect neurological conditions such as epilepsy or seizures, "
          "brain damage, a pacemaker, pregnancy, or severe mental disorders without prior medical approval. Do not use "
          "while under the influence of alcohol, mood-altering substances, or medications without consulting a physician, "
          "and individuals under 18 must be medically screened for seizure risk before use. Brainwave audio may surface "
          "strong emotions or memories as part of the process, and if this feels overwhelming, please reach out to us for support.")
FOOTER = ('No account is needed to listen. Usage is counted by device, not by name. YouMind is not a medical product. '
          'Privacy: <a href="https://youmind.org/terms-of-use-and-privacy-policy/">youmind.org/privacy</a>.')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">')

# The 2.0 hero wave (same paths and colours as protocol.html), drawn static.
WAVE = '''<svg class="hyp-wave" viewBox="0 0 900 120" preserveAspectRatio="none" aria-hidden="true">
<defs><linearGradient id="hypWave" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0b7c76"/><stop offset="0.18" stop-color="#12968d"/><stop offset="0.42" stop-color="#17aca1"/><stop offset="0.62" stop-color="#2ec9bf"/><stop offset="0.8" stop-color="#6fc094"/><stop offset="0.93" stop-color="#bfa863"/><stop offset="1" stop-color="#c79a4a"/></linearGradient>
<filter id="hypGlow" x="-6%" y="-70%" width="112%" height="240%"><feGaussianBlur stdDeviation="2.6"/></filter></defs>
<path class="s" d="M14,60 C40,80 68,40 98,60 C128,79 158,41 192,60 C226,76 260,44 298,60 C336,72 374,48 414,60 C454,67 506,60 534,60 C620,60 760,60 886,60"/>
<path class="g" d="M14,60 C40,16 68,104 98,60 C128,18 158,102 192,60 C226,24 260,96 298,60 C336,32 374,88 414,60 C454,42 506,60 534,60 C600,60 640,52 700,60 C760,68 820,56 886,60"/>
<path class="m" d="M14,60 C40,16 68,104 98,60 C128,18 158,102 192,60 C226,24 260,96 298,60 C336,32 374,88 414,60 C454,42 506,60 534,60 C600,60 640,52 700,60 C760,68 820,56 886,60"/>
<circle class="r" cx="886" cy="60" r="5"/></svg>'''

CSS = r"""
<style>
/* ===== Hyatt Regency Malta x YouMind, Bespoke 2.0 layout (tasks 161 + 162) ===== */
body:has(.hyp.t-light) { margin: 0; background: linear-gradient(180deg, #d8f8f5 0px, #e9fbfa 420px, #eefcfb 100%) !important; background-color: #eafbfa !important; }
body:has(.hyp.t-dark)  { margin: 0; background: radial-gradient(90% 620px at 100% 0, #0c4256 0%, rgba(12,66,86,0) 100%), linear-gradient(180deg, #072a3b 0px, #04192a 700px, #031424 100%) !important; background-color: #04192a !important; }
body:has(.hyp) { overflow-x: clip; }
.hyp { font-family: 'Poppins', sans-serif; font-weight: 400; font-size: 16px; color: var(--ink); -webkit-font-smoothing: antialiased; position: relative; }
.hyp *, .hyp *::before, .hyp *::after { box-sizing: border-box; }
.hyp ::selection { background: rgba(25,154,145,.25); }
.hyp a { color: inherit; }
.hyp :focus-visible { outline: 2px solid #3fd9cf; outline-offset: 3px; border-radius: 8px; }
.hyp svg { display: block; }
.hyp.t-light { --ink: #1e1f2b; --head: #021019; --body: #031728; --muted: #5b6b78; --card-bg: linear-gradient(180deg, #f4fbfb 0%, #fff 100%); --card-line: #eceff0; --line: #eceff0;
  --pill: #fff; --pill-ring: rgba(0,0,0,.06); --tile-bg: linear-gradient(180deg, rgba(25,154,145,.12), rgba(8,39,37,.06)); --tile-ink: #17808f; --accent: #17808f; --v2-play-bg: linear-gradient(180deg, #3fd9cf 0%, #199a91 100%); --v2-play-ink: #021019; }
.hyp.t-dark  { --ink: #ecf7f9; --head: #ffffff; --body: rgba(236,247,249,.86); --muted: rgba(236,247,249,.66); --card-bg: linear-gradient(180deg, rgba(255,255,255,.06) 0%, rgba(255,255,255,.03) 100%); --card-line: rgba(255,255,255,.09); --line: rgba(255,255,255,.09);
  --pill: rgba(255,255,255,.05); --pill-ring: rgba(127,226,220,.16); --tile-bg: linear-gradient(180deg, rgba(103,227,220,.18), rgba(103,227,220,.06)); --tile-ink: #7fe2dc; --accent: #67e3dc; --v2-play-bg: #d6e9ee; --v2-play-ink: #04192a; }
.hyp.t-dark .v2-card { background: linear-gradient(165deg, #0c3b4e 0%, #082c3d 52%, #061f2e 100%); border-color: rgba(127,226,220,.16); }
.hyp.t-dark .v2-art { background-color: #04192a; border-color: rgba(127,226,220,.2); }
.hyp.t-dark .v2-range { background: linear-gradient(to right, #d6e9ee 0%, #7fe2dc var(--pct, 0%), rgba(255,255,255,.12) var(--pct, 0%), rgba(255,255,255,.12) 100%); }
.hyp.t-dark .v2-range::-webkit-slider-thumb { background: #d6e9ee; border-color: #04192a; }
.hyp.t-dark .v2-ep:hover, .hyp.t-dark .v2-ep.is-active { background: rgba(127,226,220,.08); border-color: rgba(127,226,220,.2); }
.hyp.t-dark .v2-ep.is-active .v2-ep-play { background: rgba(214,233,238,.18); color: #d6e9ee; }
.hyp.t-dark .v2-ctrl:hover { color: #7fe2dc; border-color: rgba(127,226,220,.4); background: rgba(127,226,220,.08); }
.hyp.t-dark .hyp-foot { background: linear-gradient(180deg, #062536 0%, #031424 100%); }

/* Header: the 2.0 nav pill, holding the co-brand */
.hyp-head { padding: 20px 20px 0; }
.hyp-nav { display: flex; align-items: center; justify-content: space-between; gap: 24px; height: 69px; padding: 4px 18px 4px 16px; border-radius: 100px; background: var(--pill); box-shadow: inset 0 0 0 1px var(--pill-ring); max-width: 1560px; margin: 0 auto; }
.hyp-ym { width: 60px; height: auto; }
.hyp-hy { width: 150px; height: auto; }
.hyp-cobrand { display: flex; align-items: center; gap: 14px; }
.hyp-x { width: 1px; height: 28px; background: var(--pill-ring); }

/* Hero: centred two-tone title and the 2.0 wave */
.hyp-hero { position: relative; overflow: hidden; text-align: center; padding: 40px 20px 8px; max-width: 1560px; margin: 0 auto; }
.hyp-air { position: absolute; left: 50%; top: -30px; width: 140%; height: 330px; transform: translateX(-50%); pointer-events: none; opacity: .75;
  background: repeating-radial-gradient(circle at 50% 42%, rgba(25,154,145,.05) 0, rgba(25,154,145,.05) 1px, rgba(25,154,145,0) 1px, rgba(25,154,145,0) 42px);
  -webkit-mask: radial-gradient(closest-side, #000 40%, transparent); mask: radial-gradient(closest-side, #000 40%, transparent); }
.hyp-hero h1 { position: relative; margin: 0 0 12px; font-family: inherit; font-weight: 500; font-size: 32px; line-height: 1.15; letter-spacing: -0.64px; color: var(--head); }
.hyp-hero h1 span, .hyp-hero h1 em { display: inline-block; font-style: normal; }
.hyp-hero h1 em { color: #0b4560; }
.hyp.t-dark .hyp-hero h1 em { color: #7fe2dc; }
.hyp-lead { position: relative; margin: 0 auto; max-width: 36ch; font-size: 17px; line-height: 1.55; color: var(--muted); }
.hyp-wave { position: relative; width: 100%; max-width: 760px; height: 104px; margin: 6px auto 0; }
.hyp-wave .s { fill: none; stroke: #7fd8d0; stroke-width: 1.4; opacity: .3; vector-effect: non-scaling-stroke; }
.hyp-wave .g { fill: none; stroke: url(#hypWave); stroke-width: 6; opacity: .18; filter: url(#hypGlow); vector-effect: non-scaling-stroke; }
.hyp-wave .m { fill: none; stroke: url(#hypWave); stroke-width: 2.4; stroke-linecap: round; vector-effect: non-scaling-stroke; }
.hyp-wave .r { fill: #3fd9cf; stroke: rgba(63,217,207,.5); stroke-width: 4; }

/* Shell: same gutters as the 2.0 dash-shell */
.hyp-shell { max-width: 1560px; margin: 0 auto; padding: 32px 20px 64px; }
.hyp .v2-wrap { max-width: none; padding: 0; }

/* Cards: the 2.0 dash-card */
.hyp-card { padding: 22px; border-radius: 18px; background: var(--card-bg); border: 1px solid var(--card-line); box-shadow: 0 1px 2px rgba(2,16,25,.03); }
.hyp-orient { margin-top: 32px; }
.hyp-orient p { margin: 0; font-size: 17px; line-height: 1.6; color: var(--body); }
.hyp-row { display: grid; gap: 16px; margin-top: 16px; }
.hyp-card h2 { margin: 0; font-family: inherit; font-size: 24px; font-weight: 500; line-height: 1.2; color: var(--head); }
.hyp-meta { position: relative; display: block; margin-top: 6px; padding-left: 13px; font-size: 16px; line-height: 1.4; letter-spacing: .32px; color: var(--muted); }
.hyp-meta::before { content: ""; position: absolute; left: 0; top: .62em; width: 5px; height: 5px; border-radius: 50%; background: var(--accent); }
.hyp-head-row { display: flex; align-items: center; gap: 14px; margin-bottom: 18px; }
.hyp-tile { width: 48px; height: 48px; flex: none; border-radius: 16px; display: grid; place-items: center; background: var(--tile-bg); color: var(--tile-ink); }
.hyp-tile svg { width: 22px; height: 22px; }
.hyp-steps { list-style: none; margin: 0; padding: 0; }
.hyp-steps li { display: grid; grid-template-columns: 44px 1fr; gap: 14px; align-items: center; padding: 14px 0; border-top: 1px solid var(--line); }
.hyp-steps .hyp-tile { width: 44px; height: 44px; border-radius: 14px; }
.hyp-steps .hyp-tile svg { width: 20px; height: 20px; }
.hyp-steps b { display: block; font-size: 16px; font-weight: 500; line-height: 1.4; color: var(--head); }
.hyp-steps p { margin: 2px 0 0; font-size: 15px; line-height: 1.5; color: var(--body); opacity: .9; }
.hyp-safety p { margin: 0; font-size: 15px; line-height: 1.65; color: var(--body); opacity: .92; }

/* The 2.0 "listen-hero-note" */
.hyp-note { margin: 32px auto 0; max-width: 888px; text-align: center; font-size: 17px; font-weight: 500; line-height: 1.65; color: var(--muted); }
.hyp-note svg { display: inline-block; width: 20px; height: 20px; margin: 0 8px -4px 0; color: var(--accent); }

/* Choices on the spa landing page */
.hyp-choices { list-style: none; margin: 0; padding: 0; display: grid; gap: 16px; }
.hyp-choice { display: grid; gap: 14px; align-content: start; position: relative; }
.hyp-choice p { margin: 0; font-size: 16px; line-height: 1.55; color: var(--body); opacity: .9; }
.hyp-choice:hover { border-color: rgba(25,154,145,.35); }
/* 2.0 btn-explore */
.hyp a.hyp-btn { justify-self: start; display: inline-flex; align-items: center; gap: 12px; height: 44px; padding: 8px 8px 8px 20px; border-radius: 100px; background: linear-gradient(180deg, #199a91 0%, #082725 100%); color: #edf2f2; text-decoration: none; font-size: 16px; font-weight: 500; line-height: 1; letter-spacing: .32px; text-transform: uppercase; }
.hyp a.hyp-btn::after { content: ""; position: absolute; inset: 0; border-radius: 18px; }
.hyp-btn .c { width: 32px; height: 32px; border-radius: 100px; background: #fff; display: grid; place-items: center; }
.hyp .ym-arrow { width: 16px; height: 16px; display: block; object-fit: contain; }
.hyp a.hyp-back { display: inline-flex; align-items: center; gap: 12px; height: 44px; margin-top: 28px; padding: 6px 20px 6px 6px; border-radius: 100px; background: var(--pill); box-shadow: inset 0 0 0 1px var(--pill-ring); text-decoration: none; font-size: 16px; font-weight: 500; color: var(--head); }
.hyp-back .c { width: 32px; height: 32px; border-radius: 100px; background: #fff; display: grid; place-items: center; }
.hyp-back .ym-arrow { transform: scaleX(-1); }

/* Footer: the 2.0 dark gradient footer */
.hyp-foot { margin-top: 0; padding: 40px 20px; background: linear-gradient(180deg, #0d3a38 0%, #082725 100%); color: #fff; }
.hyp-foot-in { max-width: 1560px; margin: 0 auto; text-align: center; }
.hyp-foot-logos { display: flex; align-items: center; justify-content: center; gap: 18px; margin-bottom: 22px; }
.hyp-foot-logos .hyp-ym { width: 56px; } .hyp-foot-logos .hyp-hy { width: 150px; }
.hyp-foot p { margin: 0 auto; max-width: 62ch; font-size: 15px; line-height: 1.65; color: rgba(255,255,255,.82); }
.hyp-foot a { color: #fff; text-underline-offset: 3px; }
.hyp-foot .copy { margin-top: 18px; padding-top: 18px; border-top: 1px solid rgba(255,255,255,.14); max-width: none; font-size: 14px; color: rgba(255,255,255,.66); }

@media (min-width: 768px) {
  .hyp-row.two, .hyp-choices { grid-template-columns: 1fr 1fr; }
  .hyp-card h2 { font-size: 28px; }
}
@media (min-width: 1024px) {
  .hyp-head { padding: 20px 56px 0; }
  .hyp-nav { height: 79px; padding: 12px 28px 12px 40px; }
  .hyp-ym { width: 78px; } .hyp-hy { width: 190px; }
  .hyp-hero { padding: 60px 56px 8px; }
  .hyp-hero h1 { font-size: 52px; line-height: 1.15; letter-spacing: -1.04px; }
  .hyp-lead { font-size: 19px; }
  .hyp-shell { padding: 40px 56px 80px; }
  .hyp-card h2 { font-size: 32px; }
  .hyp a.hyp-btn { height: 48px; padding: 8px 8px 8px 18px; font-size: 18px; letter-spacing: .36px; }
  .hyp-btn .c { width: 36px; height: 36px; } .hyp .ym-arrow { width: 18px; height: 18px; }
  .hyp-note { font-size: 19px; }
  .hyp-foot { padding: 56px 56px 40px; }
}
""" + V2_CSS + "\n</style>"

def header(theme):
    ym, hy = (YM_WHITE, HY_WHITE) if theme == "t-dark" else (YM_DARK, HY_DARK)
    return (f'<header class="hyp-head"><nav class="hyp-nav" aria-label="Hyatt Regency Malta x YouMind">'
            f'<img class="hyp-ym" src="{ym}" alt="YouMind" width="78" height="64">'
            f'<img class="hyp-hy" src="{hy}" alt="Hyatt Regency Malta" width="190" height="39"></nav></header>')

def hero(span, em, lead=""):
    title = f"<span>{span}</span> <em>{em}</em>" if span else f"<em>{em}</em>"
    return (f'<section class="hyp-hero"><span class="hyp-air" aria-hidden="true"></span><h1>{title}</h1>'
            + (f'<p class="hyp-lead">{lead}</p>' if lead else "") + WAVE + '</section>')

def tile(name):
    return f'<span class="hyp-tile">{icon(name)}</span>'

def steps_card(items):
    lis = "".join(f'<li>{tile(ic)}<div><b>{t}</b>' + (f'<p>{x}</p>' if x else "") + '</div></li>' for ic, t, x in items)
    return (f'<article class="hyp-card"><div class="hyp-head-row">{tile("circle-play")}<div><h2 id="hyp-how">How to listen</h2></div></div>'
            f'<ol class="hyp-steps" aria-labelledby="hyp-how">{lis}</ol></article>')

def safety_card():
    return (f'<article class="hyp-card hyp-safety" aria-labelledby="hyp-safety"><div class="hyp-head-row">{tile("shield-alert")}'
            f'<div><h2 id="hyp-safety">Safety notice</h2><span class="hyp-meta">Contraindications</span></div></div><p>{SAFETY}</p></article>')

def note(text):
    return f'<p class="hyp-note">{icon("headphones")}{text}</p>'

def footer(theme):
    return (f'<footer class="hyp-foot"><div class="hyp-foot-in"><div class="hyp-foot-logos">'
            f'<img class="hyp-ym" src="{YM_WHITE}" alt="YouMind" width="56" height="46"><span class="hyp-x" style="background:rgba(255,255,255,.2)" aria-hidden="true"></span>'
            f'<img class="hyp-hy" src="{HY_WHITE}" alt="Hyatt Regency Malta" width="150" height="31"></div>'
            f'<p>{FOOTER}</p><p class="copy">© 2026 Hyatt Regency Malta + YouMind®</p></div></footer>')

def player_block(playlist):
    return (f'<div class="hyp-player">\n<!-- ===== PLAYER: keep the existing Elementor Shortcode widget here '
            f'(playlist {playlist}, same tracking). It is hidden; the 2.0 player below drives it. ===== -->\n'
            f'<div data-playlist="{playlist}" data-api-key="LOCAL-TEST" data-theme="dark"></div>\n<!-- ===== PLAYER END ===== -->\n</div>')

PREVIEW_SHIM = """<script>/* PREVIEW ONLY - not part of the Elementor pieces */
(function () {
  var PL = %s;
  window.__hyPreviewEvents = [];
  var json = function (o) { return Promise.resolve(new Response(JSON.stringify(o), { headers: { 'Content-Type': 'application/json' } })); };
  var realFetch = window.fetch;
  window.fetch = function (u, o) {
    u = String(u && u.url || u);
    if (u.indexOf('sounds.youmind.org/api/') > -1) {
      if (u.indexOf('/analytics/ingest') > -1) { try { window.__hyPreviewEvents.push(JSON.parse(o.body).event_type); } catch (e) {} return json({ ok: true }); }
      var m = u.match(/\\/playlists\\/(\\d+)(\\/insights)?/);
      if (m && !m[2] && PL[m[1]]) return json({ playlist: PL[m[1]] });
      return json({});
    }
    return realFetch.apply(this, arguments);
  };
  var A;
  Object.defineProperty(window, 'AudioInsightPlayer', { configurable: true, get: function () { return A; },
    set: function (v) { A = v; v.prototype.getTrackUrl = function (t) { return t.file_path || ''; }; } });
})();
</script>""" % PREVIEW_PL

def page(title, desc, theme_color, top, player, bottom):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="{theme_color}">
<title>{title}</title>
<meta name="description" content="{desc}">
</head>
<body>
<!-- ===== TOP START (Elementor HTML widget #1) ===== -->
{top}
<!-- ===== TOP END ===== -->
{player}
<!-- ===== BOTTOM START (Elementor HTML widget #2) ===== -->
{bottom}
<!-- ===== BOTTOM END ===== -->
{PREVIEW_SHIM}
<script src="https://sounds.youmind.org/public/audio-sdk.js"></script>
</body>
</html>
"""

def top_piece(theme, hero_html):
    return FONTS + "\n" + CSS + f'\n<div class="hyp {theme}">{header(theme)}{hero_html}</div>'

def bottom_piece(theme, inner):
    return f'<div class="hyp {theme}"><div class="hyp-shell">{V2_HTML}{inner}</div>{footer(theme)}</div>\n<script>\n{V2_JS}\n</script>'

PAGES = {}

# ---------------------------------------------------------------- 161 room / sleep page (dark)
PAGES["161-deepsleephyatt"] = page(
    "Sleep audio for tonight | Hyatt Regency Malta × YouMind",
    "Sleep audio for tonight, on your own phone. Press play when you are ready to sleep. Nothing to install.", "#0c3a38",
    top_piece("t-dark", hero("Sleep audio", "for tonight", "Press play when you are ready to sleep.")),
    player_block(47),
    bottom_piece("t-dark",
        '<div class="hyp-card hyp-orient"><p>The first night in a new bed is often the lightest. These sessions are built to help you wind down and settle. Press play, put the phone down and let it run. Nothing to install.</p></div>'
        '<div class="hyp-row two">' + steps_card([
            ('lamp', 'Get comfortable', 'Lights low, phone face down.'),
            ('circle-play', 'Lie down and press play', ''),
            ('hourglass', 'Let it run', 'You may fall asleep while it plays, and it ends on its own.'),
            ('sunrise', 'In the morning', 'Play the morning session when you get up.')]) + safety_card() + '</div>'
        + note("Headphones, earbuds or your phone's speaker, at a quiet volume. The session ends on its own.")))

# ---------------------------------------------------------------- 162 spa landing (light, no player)
def choice(name, text, ic, href):
    return (f'<li class="hyp-card hyp-choice">{tile(ic)}<div><h2>{name}</h2></div><p>{text}</p>'
            f'<a class="hyp-btn" href="{href}" aria-label="Listen to {name}"><span>Listen</span><span class="c">{YM_ARROW}</span></a></li>')

PAGES["162-hyattregencymaltaoutdoor"] = page(
    "Audio for slowing down | Hyatt Regency Malta × YouMind",
    "Choose a session, press play and close your eyes. Headphones or earbuds, at a quiet volume.", "#d8f8f5",
    FONTS + "\n" + CSS + '\n<div class="hyp t-light">' + header("t-light") + hero("Audio for", "slowing down", "Choose a session, press play and close your eyes.")
    + '<div class="hyp-shell"><ul class="hyp-choices">'
    + choice('Deep Reset', 'A session built to help you let go of the day.', 'waves', 'https://youmind.org/protocol/deepresethyatt/')
    + choice('Calm Horizon', 'A session for a few still, unhurried minutes.', 'feather', 'https://youmind.org/protocol/calmhorizonhyatt/')
    + '</ul>' + note('Headphones or earbuds, please, at a quiet volume. Each session ends on its own.') + '</div>' + footer("t-light") + '</div>',
    "", "")

# ---------------------------------------------------------------- 162 spa sessions (light)
for first, rest, slug, pl, brief in [
    ("Deep", "Reset", "deepresethyatt", 48, "Built to help you let go of the day. Settle in, press play and let it run."),
    ("Calm", "Horizon", "calmhorizonhyatt", 49, "For a few still, unhurried minutes. Settle in, press play and let it run."),
]:
    PAGES[f"162-{slug}"] = page(
        f"{first} {rest} | Hyatt Regency Malta × YouMind", brief, "#d8f8f5",
        top_piece("t-light", hero(first, rest)),
        player_block(pl),
        bottom_piece("t-light",
            f'<div class="hyp-card hyp-orient"><p>{brief}</p></div>'
            '<div class="hyp-row two">' + steps_card([
                ('armchair', 'Find a comfortable seat or lounger.', ''),
                ('headphones', 'Put on headphones or earbuds and press play.', ''),
                ('eye-closed', 'Close your eyes and let it run; it ends on its own.', '')]) + safety_card() + '</div>'
            + note('Headphones or earbuds, please, at a quiet volume. The session ends on its own.')
            + f'<a class="hyp-back" href="https://youmind.org/hyattregencymaltaoutdoor/"><span class="c">{YM_ARROW}</span>Back to both sessions</a>'))

os.makedirs(os.path.join(HERE, "elementor"), exist_ok=True)
for f in os.listdir(os.path.join(HERE, "elementor")):
    os.remove(os.path.join(HERE, "elementor", f))
for name, doc in PAGES.items():
    open(os.path.join(HERE, name + ".html"), "w", encoding="utf-8", newline="\n").write(doc)
    for part in ("TOP", "BOTTOM"):
        m = re.search(rf"<!-- ===== {part} START[^>]*>\n?(.*?)<!-- ===== {part} END", doc, re.S)
        if m and m.group(1).strip():
            open(os.path.join(HERE, "elementor", f"{name}--{part.lower()}.html"), "w", encoding="utf-8", newline="\n").write(m.group(1).strip() + "\n")
print("built:", ", ".join(PAGES))
