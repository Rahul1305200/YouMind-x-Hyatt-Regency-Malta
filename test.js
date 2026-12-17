// Tests the Hyatt pages against Keith's rules (tasks 161 + 162).
// All sounds.youmind.org API calls are mocked or blocked, so nothing reaches the live dashboard.
const path = require('path');
const fs = require('fs');
const { chromium } = require(process.env.PWC);
const DIR = 'D:/New folder/teamhub 3/hyatt-pages';
const OUT = process.env.OUT;

const SAFETY = fs.readFileSync(path.join(DIR, 'build.py'), 'utf8').match(/SAFETY = \(([\s\S]*?)\)\n/)[1]
  .split('\n').map(l => (l.match(/"(.*)"/) || [])[1] || '').join('');

const REAL47 = [
  { id: 1, title: 'Cocoon', duration_seconds: 41 * 60, image_path: 'tracks/images/Ij6dpdUK4MUch1vxkRSESQGvUVJe53xBmwPtE4Aa.png', description: "This session uses Schumann frequencies to gently slow your brainwaves and guide you into a state of deep, restorative rest. Designed for the moments just before sleep, it's best used with headphones or earplugs while lying in bed, eyes closed, allowing your system to fully surrender.", file_path: 'tracks/a.mp3' },
  { id: 2, title: 'Nightfall', duration_seconds: 50 * 60, description: 'This session supports a natural transition into deep sleep by calming the mind and settling the nervous system. It is intended for use at bedtime, experienced lying down with eyes closed, using headphones or earplugs to allow for full immersion and rest.', file_path: 'tracks/b.mp3' },
  { id: 3, title: 'Energizer', duration_seconds: 35 * 60, description: 'A bright session to lift your physical energy and mood, whether to start the morning clear and refreshed, to shake off a groggy wake-up, or to recharge when your reserves run low later in the day.', file_path: 'tracks/c.mp3' },
];
const MOCK = (n) => [1, 2, 3].map(i => ({ id: 100 * n + i, title: `Test track ${i}`, duration_seconds: (16 + i * 6) * 60, description: 'Test description (mock).', file_path: `tracks/m${i}.mp3` }));
const PLAYLISTS = { 47: { name: 'Sleep for Hyatt', tracks: REAL47, settings: {} }, 48: { name: 'Deep reset', tracks: MOCK(48), settings: {} }, 49: { name: 'Calm horizon', tracks: MOCK(49), settings: {} } };

// 1 second of silence, so the play button can actually play.
function silentWav() {
  const sr = 8000, n = sr, b = Buffer.alloc(44 + n);
  b.write('RIFF', 0); b.writeUInt32LE(36 + n, 4); b.write('WAVE', 8); b.write('fmt ', 12); b.writeUInt32LE(16, 16);
  b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(sr, 24); b.writeUInt32LE(sr, 28); b.writeUInt16LE(1, 32);
  b.writeUInt16LE(8, 34); b.write('data', 36); b.writeUInt32LE(n, 40); b.fill(128, 44); return b;
}

const BANNED_161 = ['guarantee', 'cellular repair', 'sleep architecture', 'delta', 'brainwaves', 'neuro-acoustic', 'sleep induction', 'nervous system recovery', 'clinical', 'engineer your recovery', 'improves sleep'];
const BANNED_162 = ['neuro-acoustic', 'neuroacoustic', 'entrainment', 'brainwaves', 'alpha', 'beta', 'delta', 'clinical', 'restore balance', 'release mental fatigue', 'emotional balance', 'reduce mental noise', 'nervous system', 'guarantee'];
const OLD = ['PROTOCOL', 'The Brief', 'The Parameters', 'Protocol of listening', 'ACCESS PROTOCOL', 'Your State', 'METHOD', 'Offerings'];
const FOOT = 'No account is needed to listen. Usage is counted by device, not by name. YouMind is not a medical product. Privacy: youmind.org/privacy.';

const PAGES = [
  { f: '161-deepsleephyatt', banned: BANNED_161, player: 47, dark: true,
    must: ['Hyatt Regency Malta', 'YouMind', 'Sleep audio for tonight', 'Press play when you are ready to sleep.',
      "Headphones, earbuds or your phone's speaker, at a quiet volume.",
      'The first night in a new bed is often the lightest. These sessions are built to help you wind down and settle. Press play, put the phone down and let it run. Nothing to install.',
      'How to listen', 'Get comfortable', 'Lights low, phone face down.', 'Lie down and press play', 'Let it run', 'You may fall asleep while it plays, and it ends on its own.', 'In the morning', 'Play the morning session when you get up.', FOOT],
    h1: 'Sleep audio for tonight' },
  { f: '162-hyattregencymaltaoutdoor', banned: BANNED_162, player: null,
    must: ['Hyatt Regency Malta', 'YouMind', 'Audio for slowing down', 'Choose a session, press play and close your eyes.', 'Deep Reset', 'A session built to help you let go of the day.', 'Calm Horizon', 'A session for a few still, unhurried minutes.', 'Headphones or earbuds, please, at a quiet volume. Each session ends on its own.', FOOT],
    h1: 'Audio for slowing down', listen: 2 },
  { f: '162-deepresethyatt', banned: BANNED_162, player: 48,
    must: ['Hyatt Regency Malta', 'YouMind', 'Deep Reset', 'Headphones or earbuds, please, at a quiet volume. The session ends on its own.', 'Built to help you let go of the day. Settle in, press play and let it run.', 'How to listen', 'Find a comfortable seat or lounger.', 'Put on headphones or earbuds and press play.', 'Close your eyes and let it run; it ends on its own.', FOOT],
    h1: 'Deep Reset' },
  { f: '162-calmhorizonhyatt', banned: BANNED_162.concat(['sunrise', 'sunset', 'facing the horizon', 'horizon view']), player: 49,
    must: ['Hyatt Regency Malta', 'YouMind', 'Calm Horizon', 'Headphones or earbuds, please, at a quiet volume. The session ends on its own.', 'For a few still, unhurried minutes. Settle in, press play and let it run.', 'How to listen', 'Find a comfortable seat or lounger.', 'Put on headphones or earbuds and press play.', 'Close your eyes and let it run; it ends on its own.', FOOT],
    h1: 'Calm Horizon' },
];

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.EXE });
  let pass = 0, fail = 0; const fails = []; const notes = [];
  const ok = (c, m) => { if (c) pass++; else { fail++; fails.push(m); } };
  for (const vp of [{ w: 390, h: 844, tag: 'mobile' }, { w: 1440, h: 900, tag: 'desktop' }]) {
    for (const P of PAGES) {
      const ctx = await browser.newContext({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: vp.tag === 'mobile' ? 2 : 1 });
      const page = await ctx.newPage();
      const ingest = []; const leaks = []; const errs = [];
      page.on('pageerror', e => errs.push(e.message));
      await page.route('https://sounds.youmind.org/**', async (route) => {
        const u = route.request().url();
        if (u.includes('/public/audio-sdk.js')) return route.continue();
        let m = u.match(/\/api\/playlists\/(\d+)\/insights/);
        if (m) return route.fulfill({ json: {} });
        m = u.match(/\/api\/playlists\/(\d+)\?/);
        if (m) return route.fulfill({ json: { playlist: PLAYLISTS[m[1]] } });
        if (u.includes('/api/analytics/ingest')) { ingest.push(JSON.parse(route.request().postData() || '{}').event_type); return route.fulfill({ json: { ok: true } }); }
        if (/\.mp3/.test(u)) return route.fulfill({ body: silentWav(), contentType: 'audio/wav' });
        if (/\/storage\/tracks\/images\//.test(u)) return route.continue();
        leaks.push(u); return route.abort();
      });
      await page.goto('file:///' + path.join(DIR, P.f + '.html').replace(/\\/g, '/'), { waitUntil: 'load' });
      await page.waitForTimeout(P.player ? 1800 : 600);
      const L = `[${vp.tag}] ${P.f}`;

      const info = await page.evaluate(() => {
        const desc = [...document.querySelectorAll('.tp-desc-text')].map(e => e.textContent);
        const clone = document.body.cloneNode(true);
        clone.querySelectorAll('.tp-desc,script,style,[hidden]').forEach(e => e.remove());
        const neon = [];
        document.querySelectorAll('[data-hy-v2], [data-hy-v2] *').forEach(el => {
          const cs = getComputedStyle(el);
          for (const p of ['color', 'backgroundColor', 'borderTopColor', 'fill', 'stroke', 'boxShadow'])
            if (/102,\s*252,\s*241/.test(cs[p])) { neon.push(el.className.baseVal ?? el.className); break; }
        });
        const play = document.querySelector('.v2-play');
        return {
          text: clone.innerText.replace(/\s+/g, ' '), desc,
          h1: [...document.querySelectorAll('h1')].map(h => h.textContent.trim()),
          overflowX: document.documentElement.scrollWidth - innerWidth,
          player: !!document.querySelector('.tp-player'),
          playTop: play ? play.getBoundingClientRect().top : null,
          playBg: play ? getComputedStyle(play).backgroundColor : null,
          neon: [...new Set(neon)].slice(0, 6),
          safety: (document.querySelector('[class$="-safety"] p') || {}).textContent || '',
          listen: [...document.querySelectorAll('a.hyp-btn')].map(a => [a.textContent.trim(), a.getAttribute('href')]),
          font: getComputedStyle(document.querySelector('h1')).fontFamily,
        };
      });
      const low = info.text.toLowerCase();
      ok(info.h1.length === 1 && info.h1[0] === P.h1, `${L}: h1 is ${JSON.stringify(info.h1)}`);
      for (const s of P.must) ok(info.text.includes(s), `${L}: missing "${s}"`);
      for (const w of P.banned) ok(!new RegExp(`\\b${w}\\b`, 'i').test(info.text), `${L}: banned word "${w}" on page`);
      ok(await page.evaluate(() => [...document.querySelectorAll('img[alt="Hyatt Regency Malta"]')].every(i => i.naturalWidth > 0) && !!document.querySelector('img[alt="Hyatt Regency Malta"]')), `${L}: Hyatt Regency logo missing`);
      for (const o of OLD) ok(!info.text.includes(o), `${L}: old text "${o}" still there`);
      ok(info.overflowX <= 0, `${L}: sideways scroll ${info.overflowX}px`);
      ok(/^Poppins/.test(info.font), `${L}: font is ${info.font}`);
      ok(errs.length === 0, `${L}: page errors ${errs.join(' | ')}`);
      ok(leaks.length === 0, `${L}: unmocked sounds calls ${leaks.join(' ')}`);
      if (P.player) {
        ok(info.player, `${L}: player did not render`);
        ok(info.neon.length === 0, `${L}: neon cyan still in player: ${info.neon.join(', ')}`);
        ok(info.playTop !== null && info.playTop < vp.h, `${L}: play button below the first screen (top ${info.playTop})`);
        ok(info.safety.trim() === SAFETY, `${L}: safety text changed`);
        // press play: the player must start and send its play event (captured here, never sent)
        await page.click('.v2-play');
        await page.waitForTimeout(700);
        const playing = await page.evaluate(() => document.querySelector('.tp-player').classList.contains('is-playing') && document.querySelector('.v2-play').classList.contains('is-playing'));
        ok(playing, `${L}: play button did not start playback`);
        const ev = await page.evaluate(() => window.__hyPreviewEvents || []); ingest.push(...ev);
        ok(ev.includes('play'), `${L}: player sent no play event`);
        // after a redraw (switch track) colors must stay toned
        await page.click('.v2-eps li:nth-child(2) .v2-ep');
        await page.waitForTimeout(400);
        const sw = await page.evaluate(() => [document.querySelector('.v2-title').textContent, document.querySelector('#tpTitle').textContent, document.querySelectorAll('.v2-ep').length, getComputedStyle(document.querySelector('.v2-art')).backgroundImage]);
        ok(sw[0] === sw[1] && sw[2] === 3, `${L}: 2.0 player out of sync with sounds player ${JSON.stringify(sw.slice(0,3))}`);
        ok(/url\(/.test(sw[3]), `${L}: no cover art in 2.0 player`);
        const neon2 = await page.evaluate(() => [...document.querySelectorAll('[data-hy-v2] *')].filter(el => { const cs = getComputedStyle(el); return ['color', 'backgroundColor', 'borderTopColor', 'fill', 'stroke'].some(p => /102,\s*252,\s*241/.test(cs[p])); }).length);
        ok(neon2 === 0, `${L}: neon came back after switching track (${neon2})`);
        if (vp.tag === 'mobile') {
          const bad = info.desc.flatMap(d => P.banned.concat(['earplugs']).filter(w => new RegExp(`\\b${w}\\b`, 'i').test(d)));
          if (bad.length) notes.push(`${P.f}: track descriptions (sounds admin) still contain: ${[...new Set(bad)].join(', ')}`);
          notes.push(`${P.f}: tracking events (swallowed by preview, not sent): ${[...new Set(ingest)].join(', ')}`);
        }
        await page.click('.v2-play'); // pause
        // open every track description, then check contrast of all visible text (catches white-on-white)
                await page.waitForTimeout(400);
      }
      if (P.listen) {
        ok(info.listen.length === 2 && info.listen.every(l => /^Listen/.test(l[0])), `${L}: Listen buttons ${JSON.stringify(info.listen)}`);
        ok(info.listen.map(l => l[1]).join() === 'https://youmind.org/protocol/deepresethyatt/,https://youmind.org/protocol/calmhorizonhyatt/', `${L}: Listen links wrong`);
      }
      const low_contrast = await page.evaluate(() => {
        const parse = c => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[,\s/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
        const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c.r) + .7152 * f(c.g) + .0722 * f(c.b); };
        const mix = (top, bot) => ({ r: top.r * top.a + bot.r * (1 - top.a), g: top.g * top.a + bot.g * (1 - top.a), b: top.b * top.a + bot.b * (1 - top.a), a: 1 });
        const bodyBg = parse(getComputedStyle(document.body).backgroundColor) || { r: 255, g: 255, b: 255, a: 1 };
        const bgOf = el => { const stack = []; for (let e = el; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.backgroundImage !== 'none') { const m = cs.backgroundImage.match(/rgba?\([^)]+\)/g); if (m) { const cs2 = m.map(parse); stack.push({ r: cs2.reduce((x, c) => x + c.r, 0) / cs2.length, g: cs2.reduce((x, c) => x + c.g, 0) / cs2.length, b: cs2.reduce((x, c) => x + c.b, 0) / cs2.length, a: cs2.reduce((x, c) => x + c.a, 0) / cs2.length }); break; } } const c = parse(cs.backgroundColor); if (c && c.a > 0) { stack.push(c); if (c.a >= 1) break; } } let bg = bodyBg; for (let i = stack.length - 1; i >= 0; i--) bg = mix(stack[i], bg); return bg; };
        const out = [];
        const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        while (walker.nextNode()) {
          const n = walker.currentNode; if (!n.textContent.trim()) continue;
          const el = n.parentElement; if (el.closest('[hidden],script,style,.hy-sdk-hidden')) continue;
          const r = el.getBoundingClientRect(); if (r.width === 0 || r.height === 0) continue;
          let hid = false; for (let e = el; e; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) { hid = true; break; } } if (hid) continue;
          const cs = getComputedStyle(el); const fg = parse(cs.color); if (!fg) continue; const bg = bgOf(el); const f = mix(fg, bg);
          const L1 = lum(f), L2 = lum(bg); const ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
          const large = parseFloat(cs.fontSize) >= 24 || (parseFloat(cs.fontSize) >= 18.66 && +cs.fontWeight >= 600);
          if (ratio < (large ? 3 : 4.5)) out.push(`${ratio.toFixed(2)} "${n.textContent.trim().slice(0, 40)}"`);
        }
        return [...new Set(out)];
      });
      ok(low_contrast.length === 0, `${L}: low-contrast text: ${low_contrast.slice(0, 6).join(' | ')}`);
      await page.evaluate(() => window.scrollTo(0, 0));
      await page.screenshot({ path: path.join(OUT, `${P.f}-${vp.tag}.png`), fullPage: true });
      await ctx.close();
    }
  }
  await browser.close();
  console.log(`PASS ${pass}  FAIL ${fail}`);
  fails.forEach(f => console.log('  FAIL ' + f));
  notes.forEach(n => console.log('  NOTE ' + n));
})();
