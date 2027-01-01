// The site stops polling a job's status while its tab is hidden, so finished clips waited until someone looked (found 31 Dec).
// Keep the page thinking it is visible so status keeps updating in a background tab. One job at a time and the daily limit are unchanged.
(() => { if (window.__visfix) return; window.__visfix = 1;
  Object.defineProperty(document, 'visibilityState', { configurable: true, get: () => 'visible' });
  Object.defineProperty(document, 'hidden', { configurable: true, get: () => false });
  window.addEventListener('visibilitychange', e => e.stopImmediatePropagation(), true);
})();
// Paste into the generator tab (theresanaiforthat.com/@taaft/video-generator/). One job at a time, inside the daily
// allowance. Stops by itself on any check/captcha, on two failed submits, or at 0 videos left.
// Q.items: {id, prompt, ori:'landscape'|'portrait', ref?:{id|src, t}, refs?:[{id|src, t}, ...]}   Q.results: {id:url}   Q.log: [id, submitted, ahead, done]
(() => {
  if (window.Q && window.Q.timer) clearInterval(window.Q.timer);
  const old = window.Q || {};
  const Q = window.Q = { items: old.items || [], results: old.results || {}, log: old.log || [], cur: old.cur || null, fails: 0, busy: false, stop: '' };
  const now = () => new Date().toTimeString().slice(0, 5);
  const btn = () => [...document.querySelectorAll('button')].find(x => /Generat(e|ing)/.test(x.innerText) && x.innerText.length < 40);
  const left = () => +((document.body.innerText.match(/(\d+) of 100 videos left today/) || [])[1] ?? -1);
  const newest = () => { const v = document.querySelector('video'); return v ? (v.currentSrc || v.src || '').split('#')[0] : ''; };
  const status = () => [...document.querySelectorAll('[role=status]')].map(x => x.innerText.trim()).filter(Boolean).join(' | ').slice(0, 120);
  const save = () => { try { localStorage.setItem('ckq', JSON.stringify({ items: Q.items, results: Q.results, log: Q.log, cur: Q.cur })); } catch (e) {} };
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  async function frame(src, t, n = 1) {
    const v = document.createElement('video'); v.crossOrigin = 'anonymous'; v.muted = true; v.src = src + '?r=' + Date.now() % 1e5;
    await new Promise((r, j) => { v.onloadedmetadata = r; v.onerror = () => j('video error'); });
    v.currentTime = t; await new Promise(r => v.onseeked = r);
    const c = document.createElement('canvas'); c.width = v.videoWidth; c.height = v.videoHeight; c.getContext('2d').drawImage(v, 0, 0);
    return new File([await new Promise(r => c.toBlob(r, 'image/png'))], 'ref' + n + '.png', { type: 'image/png' });
  }
  async function submit(it) {
    const inp = document.querySelector('#videogen_image_input');
    for (let i = 0; i < 8; i++) {   // one per pass: the page redraws after each removal
      const x = [...document.querySelectorAll('button')].find(b => /remove image|clear image/i.test(b.getAttribute('aria-label') || ''));
      if (!x) break; x.click(); await sleep(400);
    }
    const dt = new DataTransfer();
    const refs = it.refs || (it.ref ? [it.ref] : []);   // up to 6; in the prompt: <Image 1>, <Image 2> in this order
    for (let i = 0; i < refs.length; i++) dt.items.add(await frame(refs[i].src || Q.results[refs[i].id], refs[i].t, i + 1));
    inp.files = dt.files; inp.dispatchEvent(new Event('change', { bubbles: true }));
    const ta = document.querySelector('textarea#user_input');
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(ta, it.prompt); ta.dispatchEvent(new Event('input', { bubbles: true }));
    await sleep(1200);
    document.querySelector(`input[type=radio][value=${it.ori}]`).click();
    await sleep(600);
    if (!document.querySelector(`input[type=radio][value=${it.ori}]`).checked) throw 'orientation';
    const before = left(); btn().click(); await sleep(9000);
    if (left() !== before - 1) throw 'counter ' + before + '->' + left();
    return (status().match(/([\d,]+) videos ahead/) || [])[1] || '?';
  }
  async function tick() {
    if (Q.busy || Q.stop) return; Q.busy = true;
    try {
      if (document.querySelector('iframe[src*="captcha"],iframe[src*="challenges.cloudflare"]')?.offsetParent) { Q.stop = 'check on page'; return; }
      const b = btn(); if (!b || !/Generate$/.test(b.innerText.trim())) return;
      if (Q.cur) {
        const n = newest();
        if (n && n !== Q.cur.last) { Q.results[Q.cur.id] = n; Q.log.push([Q.cur.id, Q.cur.at, Q.cur.ahead, now()]); Q.cur = null; Q.fails = 0; }
        else if (/fail|error/i.test(status()) || Date.now() - (Q.cur.ms || 0) > 5.4e6) { Q.log.push([Q.cur.id, Q.cur.at, Q.cur.ahead, 'FAILED ' + status()]); if (Q.cur.item && !Q.cur.item.again) { Q.cur.item.again = 1; Q.items.unshift(Q.cur.item); } Q.cur = null; }
        else { Q.wait = (Q.wait || 0) + 1; if (Q.wait < 20) return; Q.wait = 0; Q.log.push([Q.cur.id, Q.cur.at, Q.cur.ahead, 'NO NEW CLIP ' + status()]); if (Q.cur.item && !Q.cur.item.again) { Q.cur.item.again = 1; Q.items.unshift(Q.cur.item); } Q.cur = null; }
        save();
      }
      if (!Q.items.length) return;
      if (left() === 0) return;                       // wait for the daily reset
      const it = Q.items[0], last = newest();
      try { const ahead = await submit(it); Q.items.splice(Q.items.indexOf(it), 1); Q.wait = 0; Q.cur = { id: it.id, item: it, last, at: now(), ms: Date.now(), ahead }; Q.fails = 0; }
      catch (e) { Q.fails++; Q.err = it.id + ': ' + e; if (Q.fails >= 2) Q.stop = 'two failed submits: ' + Q.err; }
      save();
    } finally { Q.busy = false; }
  }
  Q.timer = setInterval(tick, 4000);
  Q.info = () => JSON.stringify({ t: now(), left: left(), btn: btn()?.innerText.trim(), st: status(), cur: Q.cur && [Q.cur.id, Q.cur.at, Q.cur.ahead], todo: Q.items.map(i => i.id).join(','), err: Q.err, stop: Q.stop, log: Q.log.slice(-8), res: Object.fromEntries(Object.entries(Q.results).map(([k, v]) => [k, v.split('/').pop()])) });
  return 'runner on';
})()
