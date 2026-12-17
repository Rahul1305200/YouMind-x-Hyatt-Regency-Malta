# Bespoke 2.0 player parts (styles + markup), used by build.py
V2_CSS = r"""
/* ---- Bespoke 2.0 player (same layout, sizes and colors as updated-protocol/protocol.html) ---- */
.hy-sdk-hidden { position: absolute !important; left: -10000px !important; top: 0 !important; width: 640px !important; overflow: hidden !important; pointer-events: none !important; }
.v2-wrap { width: 100%; max-width: 1120px; margin: 0 auto; padding: 0 20px; box-sizing: border-box; font-family: 'Poppins', Arial, sans-serif; }
.v2-wrap * { box-sizing: border-box; }
.v2-card { position: relative; border-radius: 20px; border: 1px solid rgba(25,154,145,.16); background: linear-gradient(165deg, #0f4845 0%, #0a3533 52%, #082928 100%); box-shadow: 0 16px 48px rgba(2,16,25,.14), inset 0 0 0 1px rgba(255,255,255,.04); overflow: hidden; color: #fff; }
.v2-player { display: grid; grid-template-columns: 1fr; justify-items: center; text-align: center; gap: 18px; padding: 22px 18px 18px; }
.v2-art { width: 156px; height: 156px; border-radius: 16px; background: rgba(4,25,28,.65) center / cover no-repeat; border: 1px solid rgba(95,227,218,.22); box-shadow: 0 12px 28px rgba(0,0,0,.28); }
.v2-body { width: 100%; min-width: 0; }
.v2-ep-label { margin: 0 0 8px; font-size: 13px; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; color: rgba(255,255,255,.58); }
.v2-title { margin: 0 0 18px; font-family: inherit; font-weight: 500; font-size: 26px; line-height: 1.15; letter-spacing: -.01em; color: #fff; }
.v2-controls { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 8px; }
.v2-play { width: 56px; height: 56px; flex: none; border: 0; border-radius: 50%; display: grid; place-items: center; background: var(--v2-play-bg); color: var(--v2-play-ink); cursor: pointer; box-shadow: 0 6px 18px rgba(25,154,145,.3); transition: transform .15s ease; }
.v2-play:hover { transform: scale(1.04); } .v2-play:active { transform: scale(.97); }
.v2-play svg { width: 24px; height: 24px; display: block; }
.v2-play .i-pause, .v2-play.is-playing .i-play { display: none; } .v2-play.is-playing .i-pause { display: block; }
.v2-ctrl { min-width: 48px; height: 44px; padding: 0 14px; border-radius: 100px; border: 1px solid rgba(255,255,255,.14); background: rgba(255,255,255,.06); color: rgba(255,255,255,.86); font: 500 16px/1 'Poppins', Arial, sans-serif; letter-spacing: .02em; cursor: pointer; display: inline-flex; align-items: center; justify-content: center; transition: border-color .15s ease, background .15s ease, color .15s ease; }
.v2-ctrl:hover { border-color: rgba(95,227,218,.45); background: rgba(95,227,218,.1); color: #3fd9cf; }
.v2-mute { width: 48px; padding: 0; } .v2-mute svg { width: 20px; height: 20px; display: block; }
.v2-mute .off, .v2-mute.is-muted .w { display: none; } .v2-mute.is-muted .off { display: block; } .v2-mute.is-muted { opacity: .6; }
.v2-foot { margin-top: 18px; }
.v2-range { display: block; width: 100%; height: 8px; margin: 0 0 10px; -webkit-appearance: none; appearance: none; border-radius: 100px; background: linear-gradient(to right, #3fd9cf 0%, #199a91 var(--pct, 0%), rgba(255,255,255,.12) var(--pct, 0%), rgba(255,255,255,.12) 100%); cursor: pointer; }
.v2-range::-webkit-slider-thumb { -webkit-appearance: none; width: 18px; height: 18px; border-radius: 50%; border: 2px solid #082725; background: #3fd9cf; box-shadow: 0 2px 8px rgba(25,154,145,.45); cursor: grab; }
.v2-range::-moz-range-thumb { width: 18px; height: 18px; border-radius: 50%; border: 2px solid #082725; background: #3fd9cf; cursor: grab; }
.v2-range:focus-visible, .v2-ctrl:focus-visible, .v2-play:focus-visible, .v2-ep:focus-visible { outline: 2px solid #3fd9cf; outline-offset: 3px; }
.v2-time { display: flex; justify-content: flex-end; gap: 8px; font-size: 14px; font-weight: 500; color: rgba(255,255,255,.58); font-variant-numeric: tabular-nums; }
.v2-time .sep { opacity: .35; }
.v2-episodes { padding: 16px 16px 18px; border-top: 1px solid rgba(255,255,255,.08); }
.v2-eps-label { margin: 0 0 12px; font-size: 13px; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; color: rgba(255,255,255,.55); }
.v2-eps { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 8px; }
.v2-ep { width: 100%; display: grid; grid-template-columns: 32px minmax(0,1fr); align-items: center; gap: 12px; padding: 12px; border: 1px solid transparent; border-radius: 12px; background: rgba(255,255,255,.04); font-family: inherit; text-align: left; cursor: pointer; color: inherit; transition: background .15s ease, border-color .15s ease; }
.v2-ep:hover, .v2-ep.is-active { background: rgba(95,227,218,.1); border-color: rgba(95,227,218,.22); }
.v2-ep-play { width: 32px; height: 32px; border-radius: 50%; display: grid; place-items: center; background: rgba(255,255,255,.08); color: rgba(255,255,255,.75); }
.v2-ep-play svg { width: 14px; height: 14px; display: block; }
.v2-ep-play .i-pause, .v2-ep.is-playing .v2-ep-play .i-play { display: none; } .v2-ep.is-playing .v2-ep-play .i-pause { display: block; }
.v2-ep.is-active .v2-ep-play { background: rgba(63,217,207,.22); color: #3fd9cf; }
.v2-ep-top { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; }
.v2-ep-name { font-size: 16px; font-weight: 500; color: rgba(255,255,255,.95); }
.v2-ep-dur { font-size: 14px; color: rgba(255,255,255,.72); white-space: nowrap; }
.v2-ep-note { display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; margin-top: 4px; font-size: 14px; line-height: 1.45; color: rgba(255,255,255,.66); }
.v2-ep-note:empty { display: none; }
@media (min-width: 900px) {
  .v2-wrap { padding: 0 24px; }
  .v2-card { display: grid; grid-template-columns: minmax(0,1fr) 380px; align-items: stretch; }
  .v2-player { grid-template-columns: 200px minmax(0,1fr); justify-items: stretch; text-align: left; align-items: center; gap: 30px; padding: 32px; }
  .v2-art { width: 200px; height: 200px; border-radius: 18px; }
  .v2-title { font-size: 34px; }
  .v2-controls { justify-content: flex-start; }
  .v2-episodes { border-top: 0; border-left: 1px solid rgba(255,255,255,.08); padding: 28px; }
}
"""
V2_HTML = '<div class="v2-wrap" data-hy-v2>\n  <div class="v2-card">\n    <div class="v2-player">\n      <div class="v2-art" role="img" aria-label="Session artwork"></div>\n      <div class="v2-body">\n        <p class="v2-ep-label">Session 1</p>\n        <h2 class="v2-title">Loading sessions</h2>\n        <div class="v2-controls">\n          <button type="button" class="v2-play" aria-label="Play"><svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6.5v11l10-5.5L8 6.5z" fill="currentColor"/></svg><svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6h3v12H8V6zm5 0h3v12h-3V6z" fill="currentColor"/></svg></button>\n          <button type="button" class="v2-ctrl v2-back" aria-label="Back 10 seconds">&minus;10s</button>\n          <button type="button" class="v2-ctrl v2-speed" aria-label="Playback speed">1&times;</button>\n          <button type="button" class="v2-ctrl v2-fwd" aria-label="Forward 30 seconds">+30s</button>\n          <button type="button" class="v2-ctrl v2-mute" aria-label="Mute"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 9v6h4l5 4V5L9 9H5z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path class="w" d="M16.5 9.5a3.5 3.5 0 010 5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path class="w" d="M19 7a6.5 6.5 0 010 10" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" opacity=".75"/><path class="off" d="M18 8l4 8M22 8l-4 8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>\n        </div>\n        <div class="v2-foot">\n          <input type="range" class="v2-range" min="0" max="1000" value="0" aria-label="Session progress">\n          <div class="v2-time"><span class="v2-now">00:00</span><span class="sep" aria-hidden="true">|</span><span class="v2-dur">00:00</span></div>\n        </div>\n      </div>\n    </div>\n    <div class="v2-episodes">\n      <p class="v2-eps-label">More sessions</p>\n      <ul class="v2-eps"></ul>\n    </div>\n  </div>\n</div>'

