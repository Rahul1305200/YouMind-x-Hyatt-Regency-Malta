/* Bespoke 2.0 style player for the Hyatt pages.
   The YouMind sounds player (shortcode widget, data-playlist) still runs on the page, hidden off screen,
   and does all the playing and tracking. This file only draws the 2.0 controls and presses the sounds
   player's own buttons, so scans, plays and ratings are counted exactly as before. */
(function () {
  var VOL = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 9v6h4l5 4V5L9 9H5z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path class="w" d="M16.5 9.5a3.5 3.5 0 010 5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path class="w" d="M19 7a6.5 6.5 0 010 10" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" opacity=".75"/><path class="off" d="M18 8l4 8M22 8l-4 8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
  var PLAY = '<svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6.5v11l10-5.5L8 6.5z" fill="currentColor"/></svg><svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6h3v12H8V6zm5 0h3v12h-3V6z" fill="currentColor"/></svg>';

  function boot() {
    var ui = document.querySelector('[data-hy-v2]');
    var host = document.querySelector('[data-playlist]');
    if (!ui || !host) return;
    host.classList.add('hy-sdk-hidden');
    host.setAttribute('aria-hidden', 'true');
    var q = function (s) { return host.querySelector(s); };
    var $ = function (s) { return ui.querySelector(s); };
    var built = 0, observer;

    function text(el) { return el ? el.textContent.replace(/\s+/g, ' ').trim() : ''; }

    function buildList() {
      var items = host.querySelectorAll('.tp-item');
      var ul = $('.v2-eps');
      ul.innerHTML = '';
      items.forEach(function (it) {
        var i = it.getAttribute('data-i');
        var li = document.createElement('li');
        var b = document.createElement('button');
        b.type = 'button';
        b.className = 'v2-ep';
        b.setAttribute('data-i', i);
        b.innerHTML = '<span class="v2-ep-play" aria-hidden="true">' + PLAY + '</span>' +
          '<span class="v2-ep-copy"><span class="v2-ep-top"><strong class="v2-ep-name"></strong><small class="v2-ep-dur"></small></span>' +
          '</span>';
        b.querySelector('.v2-ep-name').textContent = text(it.querySelector('.tp-row-name'));
        b.querySelector('.v2-ep-dur').textContent = text(it.querySelector('.tp-row-dur'));
                b.addEventListener('click', function () { var r = q('.tp-item[data-i="' + i + '"] .tp-row'); if (r) r.click(); });
        li.appendChild(b);
        ul.appendChild(li);
      });
      built = items.length;
    }

    function sync() {
      if (!q('#tpPlayer')) return;
      if (host.querySelectorAll('.tp-item').length !== built) buildList();
      var player = q('#tpPlayer');
      var playing = player.classList.contains('is-playing');
      $('.v2-play').classList.toggle('is-playing', playing);
      $('.v2-play').setAttribute('aria-label', playing ? 'Pause' : 'Play');
      $('.v2-ep-label').textContent = text(q('#tpMeta'));
      $('.v2-title').textContent = text(q('#tpTitle'));
      var img = q('#tpArt img');
      var art = $('.v2-art');
      if (img && art.getAttribute('data-src') !== img.src) { art.setAttribute('data-src', img.src); art.style.backgroundImage = 'url("' + img.src + '")'; }
      $('.v2-now').textContent = text(q('#tpNow'));
      $('.v2-dur').textContent = text(q('#tpDur'));
      var pct = parseFloat((q('#tpFill') || {}).style ? q('#tpFill').style.width : 0) || 0;
      var range = $('.v2-range');
      if (!range.matches(':active')) range.value = Math.round(pct * 10);
      range.style.setProperty('--pct', pct + '%');
      $('.v2-speed').textContent = text(q('#tpSpeed')).replace(/X$/i, '×');
      $('.v2-mute').classList.toggle('is-muted', player.classList.contains('is-muted'));
      var active = host.querySelector('.tp-item.is-active');
      var ai = active ? active.getAttribute('data-i') : '0';
      ui.querySelectorAll('.v2-ep').forEach(function (b) {
        var on = b.getAttribute('data-i') === ai;
        b.classList.toggle('is-active', on);
        b.classList.toggle('is-playing', on && playing);
        if (on) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
      });
    }

    function wire() {
      if (!q('#tpPlay')) return false;
      host.querySelectorAll('button,[tabindex]').forEach(function (el) { el.setAttribute('tabindex', '-1'); });
      $('.v2-play').addEventListener('click', function () { q('#tpPlay').click(); });
      $('.v2-back').addEventListener('click', function () { q('#tpBack').click(); });
      $('.v2-fwd').addEventListener('click', function () { q('#tpFwd').click(); });
      $('.v2-speed').addEventListener('click', function () { q('#tpSpeed').click(); });
      $('.v2-mute').addEventListener('click', function () { q('#tpMute').click(); });
      $('.v2-range').addEventListener('input', function (e) {
        var bar = q('#tpBar'); var r = bar.getBoundingClientRect();
        bar.dispatchEvent(new MouseEvent('click', { bubbles: true, clientX: r.left + r.width * (e.target.value / 1000), clientY: r.top + 1 }));
      });
      buildList();
      sync();
      observer = new MutationObserver(sync);
      observer.observe(host, { subtree: true, childList: true, attributes: true, characterData: true, attributeFilter: ['class', 'style', 'src'] });
      ui.classList.add('is-ready');
      return true;
    }

    if (!wire()) {
      var wait = new MutationObserver(function () { if (wire()) wait.disconnect(); });
      wait.observe(host, { childList: true, subtree: true });
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
