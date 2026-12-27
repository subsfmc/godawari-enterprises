/* Godawari Enterprises test site. One script for every page; each page sets <body data-page>.
   TEST VERSION: nothing is sent anywhere. WhatsApp and call buttons open a preview. */
{
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const root = document.documentElement;
const page = document.body.dataset.page;
root.classList.add('js');
const RM = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
const store = {
  get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} },
  del(k) { try { localStorage.removeItem(k); } catch (e) {} }
};

/* ---------- messages in three languages ---------- */
const M = {
  products: { en: '{0} products', hi: '{0} प्रोडक्ट', mr: '{0} प्रॉडक्ट' },
  product1: { en: '1 product', hi: '1 प्रोडक्ट', mr: '1 प्रॉडक्ट' },
  cmpN: { en: '{0} of 3 picked to compare', hi: 'तुलना के लिए {0}/3 चुने', mr: 'तुलनेसाठी {0}/3 निवडले' },
  cmpMax: { en: 'You can compare up to 3 cabins.', hi: 'आप 3 केबिन तक तुलना कर सकते हैं।', mr: 'तुम्ही 3 केबिनपर्यंत तुलना करू शकता.' },
  addons: { en: '{0} add-ons', hi: '{0} ऐड-ऑन', mr: '{0} ॲड-ऑन' },
  addon1: { en: '1 add-on', hi: '1 ऐड-ऑन', mr: '1 ॲड-ऑन' },
  qty: { en: 'qty {0}', hi: 'संख्या {0}', mr: 'संख्या {0}' },
  copied: { en: 'Copied', hi: 'कॉपी हो गया', mr: 'कॉपी झाले' },
  copyFail: { en: 'Select the text and copy it', hi: 'टेक्स्ट चुनकर कॉपी करें', mr: 'मजकूर निवडून कॉपी करा' },
  eName: { en: 'Please enter your name.', hi: 'कृपया अपना नाम लिखें।', mr: 'कृपया तुमचे नाव लिहा.' },
  eMob: { en: 'Enter a 10-digit Indian mobile number, for example 98220 12345.', hi: '10 अंकों का भारतीय मोबाइल नंबर लिखें, जैसे 98220 12345।', mr: '10 अंकी भारतीय मोबाइल नंबर लिहा, उदा. 98220 12345.' },
  eCity: { en: 'Please enter the city or district of the site.', hi: 'कृपया साइट का शहर या ज़िला लिखें।', mr: 'कृपया साइटचे शहर किंवा जिल्हा लिहा.' },
  ePin: { en: 'A PIN code has 6 digits and does not start with 0.', hi: 'पिन कोड 6 अंकों का होता है और 0 से शुरू नहीं होता।', mr: 'पिन कोड 6 अंकी असतो आणि 0 ने सुरू होत नाही.' },
  eDate: { en: 'Pick a date from today onwards.', hi: 'आज या उसके बाद की तारीख़ चुनें।', mr: 'आज किंवा त्यानंतरची तारीख निवडा.' },
  eQty: { en: 'Quantity must be a whole number from 1 to 500.', hi: 'संख्या 1 से 500 के बीच होनी चाहिए।', mr: 'संख्या 1 ते 500 दरम्यान असावी.' },
  eCustom: { en: 'Please write the size you need.', hi: 'कृपया अपना साइज़ लिखें।', mr: 'कृपया तुमचा साइज लिहा.' },
  eType: { en: 'Pick what you need, or Not sure yet.', hi: 'क्या चाहिए चुनें, या अभी तय नहीं।', mr: 'काय हवे ते निवडा, किंवा अजून ठरले नाही.' },
  eMail: { en: 'This email address does not look right.', hi: 'यह ईमेल सही नहीं लगता।', mr: 'हा ईमेल बरोबर वाटत नाही.' },
  eMsg: { en: 'Please write a short message.', hi: 'कृपया छोटा सा मैसेज लिखें।', mr: 'कृपया छोटा मेसेज लिहा.' },
  fixN: { en: 'Please fix {0} thing(s) above.', hi: 'कृपया ऊपर की {0} बात ठीक करें।', mr: 'कृपया वरील {0} गोष्ट दुरुस्त करा.' },
  stepOf: { en: 'Step {0} of 5', hi: 'स्टेप {0} / 5', mr: 'स्टेप {0} / 5' },
  edit: { en: 'Edit', hi: 'बदलें', mr: 'बदला' },
  faqN: { en: '{0} questions match', hi: '{0} सवाल मिले', mr: '{0} प्रश्न जुळले' },
  added: { en: 'Added to your enquiry list', hi: 'आपकी सूची में जोड़ा गया', mr: 'तुमच्या यादीत जोडले' },
  viewList: { en: 'View list', hi: 'सूची देखें', mr: 'यादी पाहा' },
  remove: { en: 'Remove', hi: 'हटाएँ', mr: 'काढा' },
  add: { en: 'Add to enquiry', hi: 'सूची में जोड़ें', mr: 'यादीत जोडा' },
  qtyL: { en: 'Quantity', hi: 'संख्या', mr: 'संख्या' }
};
const lang = () => root.dataset.lang || 'en';
const m = (k, ...a) => { let s = (M[k] && (M[k][lang()] || M[k].en)) || k; a.forEach((v, i) => { s = s.replace('{' + i + '}', v); }); return s; };

/* ---------- language toggle ---------- */
const cap = s => s[0].toUpperCase() + s.slice(1);
function setLang(l) {
  if (!['en', 'hi', 'mr'].includes(l)) l = 'en';
  root.dataset.lang = l; root.lang = l;
  $$('.langs input').forEach(i => { i.checked = i.value === l; i.parentNode.classList.toggle('on', i.checked); });
  $$('[data-ph-en]').forEach(e => { e.placeholder = e.dataset['ph' + cap(l)] || e.dataset.phEn; });
  $$('option[data-t-en]').forEach(o => { o.textContent = o.dataset['t' + cap(l)] || o.dataset.tEn; });
  store.set('gw-lang', l);
  document.dispatchEvent(new CustomEvent('gw:lang'));
}
$$('.langs input').forEach(i => i.addEventListener('change', () => setLang(i.value)));
setLang(store.get('gw-lang') || 'en');

/* ---------- night mode ---------- */
const nightBtn = $('#night');
const setNight = (on, save) => { if (on) root.dataset.night = '1'; else delete root.dataset.night; nightBtn?.setAttribute('aria-pressed', String(!!on)); if (save) store.set('gw-night', !!on); };
setNight(root.dataset.night === '1');
nightBtn?.addEventListener('click', () => setNight(root.dataset.night !== '1', true));
if (window.matchMedia && store.get('gw-night') === null) { const mq = matchMedia('(prefers-color-scheme: dark)'); mq.addEventListener?.('change', e => setNight(e.matches)); }

/* ---------- radio pills: keep .on on the checked label ---------- */
const syncRadios = name => $$(`input[type=radio][name="${name}"]`).forEach(i => i.closest('label')?.classList.toggle('on', i.checked));
document.addEventListener('change', e => { if (e.target.type === 'radio' && e.target.name !== 'lang') syncRadios(e.target.name); });

/* ---------- dialogs ---------- */
const openDlg = d => { if (!d) return; if (d.showModal) { if (!d.open) d.showModal(); } else d.setAttribute('open', ''); };
const closeDlg = d => { if (!d) return; if (d.close) d.close(); else d.removeAttribute('open'); };
document.addEventListener('click', e => {
  const c = e.target.closest('[data-close]'); if (c) { closeDlg(c.closest('dialog')); return; }
  const o = e.target.closest('[data-open]'); if (o) { openDlg(document.getElementById(o.dataset.open)); return; }
  if (e.target.tagName === 'DIALOG') closeDlg(e.target); /* click on backdrop */
});

/* ---------- mobile menu ---------- */
const drawer = $('#drawer'), menuBtn = $('.menu-btn');
const setDrawer = open => {
  if (!drawer) return;
  drawer.hidden = !open; menuBtn?.setAttribute('aria-expanded', String(open));
  document.body.style.overflow = open ? 'hidden' : '';
  if (open) $('.x', drawer)?.focus(); else menuBtn?.focus();
};
menuBtn?.addEventListener('click', () => setDrawer(true));
drawer?.addEventListener('click', e => { if (e.target === drawer || e.target.closest('[data-close-drawer]')) setDrawer(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && drawer && !drawer.hidden) setDrawer(false); });
$$('#drawer nav a').forEach(a => a.addEventListener('click', () => { drawer.hidden = true; document.body.style.overflow = ''; }));

/* ---------- WhatsApp hand-off and call (test: preview only) ---------- */
let summary = null; /* pages set this to add the visitor's choices */
function waText(topic, from) {
  const lines = ['Hello Godawari, I am interested in: ' + topic];
  const extra = from === 'sel' ? (summary && summary()) : (from && forms[from] ? forms[from]() : '');
  if (extra) lines.push(extra);
  if (!extra || from === 'sel') lines.push('Site location: ', 'When needed: ');
  return lines.join('\n');
}
const forms = {}; /* form id -> function returning a text summary */
document.addEventListener('click', e => {
  const w = e.target.closest('[data-wa]');
  if (w) {
    e.preventDefault();
    const txt = waText(w.dataset.wa, w.hasAttribute('data-sel') ? 'sel' : w.dataset.from);
    $('#wa-msg').textContent = txt;
    $('#wa-open').href = 'https://wa.me/?text=' + encodeURIComponent(txt);
    $('#wa-copy').textContent = $('#wa-copy').dataset.label || $('#wa-copy').textContent;
    openDlg($('#wa-dlg'));
    return;
  }
  if (e.target.closest('[data-call]')) { e.preventDefault(); openDlg($('#call-dlg')); }
});
const copyBtn = $('#wa-copy');
if (copyBtn) {
  copyBtn.dataset.label = copyBtn.innerHTML;
  copyBtn.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText($('#wa-msg').textContent); copyBtn.textContent = m('copied'); }
    catch (err) {
      const r = document.createRange(); r.selectNodeContents($('#wa-msg'));
      const s = getSelection(); s.removeAllRanges(); s.addRange(r); copyBtn.textContent = m('copyFail');
    }
    setTimeout(() => { copyBtn.innerHTML = copyBtn.dataset.label; }, 2200);
  });
}

/* ---------- validation helpers ---------- */
const cleanMob = v => v.replace(/[\s\-()]/g, '').replace(/^(\+91|0091|91(?=\d{10}$)|0)/, '');
const V = {
  name: v => v.trim().length >= 2,
  mob: v => /^[6-9]\d{9}$/.test(cleanMob(v)),
  city: v => v.trim().length >= 2,
  pin: v => !v.trim() || /^[1-9]\d{5}$/.test(v.trim()),
  mail: v => !v.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()),
  qty: v => /^\d+$/.test(String(v).trim()) && +v >= 1 && +v <= 500,
  date: v => { if (!v) return true; const t = new Date(); const today = new Date(t.getFullYear(), t.getMonth(), t.getDate()); const [y, mo, d] = v.split('-').map(Number); return new Date(y, mo - 1, d) >= today; },
  msg: v => v.trim().length >= 3
};
function check(el, ok, msgKey) {
  const err = document.getElementById(el.id + '-e');
  el.setAttribute('aria-invalid', ok ? 'false' : 'true');
  if (err) { err.textContent = ok ? '' : m(msgKey); err.dataset.k = ok ? '' : msgKey; }
  return ok;
}
document.addEventListener('gw:lang', () => $$('.err').forEach(e => { if (e.dataset.k) e.textContent = m(e.dataset.k); }));
const todayISO = () => { const t = new Date(); return t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); };


/* ================= shop feel: enquiry list, quick view, carousels, motion ================= */
const P = window.GW_P || {};
const LI = { en: 0, hi: 1, mr: 2 };
const tr = a => Array.isArray(a) ? (a[LI[lang()]] || a[0]) : (a || '');
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
let items = (store.get('gw-cart') || []).filter(i => P[i.slug]);
const cartEl = $('#cart');
function saveCart(bump) { store.set('gw-cart', items); renderCart(bump); }
function addItem(it, from) {
  const k = it.slug + '|' + it.size + '|' + it.mat + '|' + (it.addons || []).join(',');
  const ex = items.find(x => x.k === k);
  if (ex) ex.qty = Math.min(500, ex.qty + it.qty); else items.push(Object.assign({ addons: [] }, it, { k }));
  saveCart(true); fly(from); toast(m('added') + ': ' + tr(P[it.slug].n));
}
function renderCart(bump) {
  const n = items.reduce((s, i) => s + i.qty, 0);
  $$('[data-cart-n]').forEach(e => { e.textContent = n; e.classList.toggle('zero', !n); });
  if (bump && !RM) $$('.cart-btn').forEach(b => { b.classList.remove('bump'); void b.offsetWidth; b.classList.add('bump'); });
  const list = $('#cart-list'); if (!list) return;
  list.innerHTML = items.map((i, x) => { const p = P[i.slug]; return `<li><img src="img/${p.art}.svg" alt="" width="96" height="64"><div class="ci"><a href="${p.u}">${esc(tr(p.n))}</a><span>${esc(i.size)} · ${esc(i.mat)}${i.addons.length ? ' · ' + esc(i.addons.join(', ')) : ''}</span>
<div class="ci-row"><div class="stepper sm" role="group" aria-label="${m('qtyL')}"><button type="button" data-ci="${x}" data-act="dec" aria-label="One less">−</button><output>${i.qty}</output><button type="button" data-ci="${x}" data-act="inc" aria-label="One more">+</button></div><button type="button" class="linkbtn" data-ci="${x}" data-act="del">${m('remove')}</button></div></div></li>`; }).join('');
  $('#cart-empty').hidden = !!items.length; $('#cart-foot').hidden = !items.length;
  if (window.quoteCart) window.quoteCart();
}
forms.cart = () => items.map((i, x) => (x + 1) + '. ' + P[i.slug].n[0] + ': ' + i.size + ', ' + i.mat + ', qty ' + i.qty + (i.addons.length ? ', add-ons: ' + i.addons.join(', ') : '')).join('\n');
const setCart = open => { if (!cartEl) return; cartEl.hidden = !open; document.body.style.overflow = open ? 'hidden' : ''; if (open) { (window.requestAnimationFrame || setTimeout)(() => cartEl.classList.add('open')); $('.x', cartEl).focus(); } else cartEl.classList.remove('open'); };
function toast(t) {
  const el = $('#toast'); if (!el) return;
  el.innerHTML = `<span>${esc(t)}</span><button type="button" class="linkbtn" data-open-cart>${m('viewList')}</button>`;
  el.hidden = false; el.classList.remove('show'); void el.offsetWidth; el.classList.add('show');
  clearTimeout(toast.t); toast.t = setTimeout(() => { el.classList.remove('show'); setTimeout(() => { el.hidden = true; }, 300); }, 2600);
}
function fly(from) {
  const t = $$('.cart-btn').find(b => b.offsetParent !== null) || $('.cart-btn');
  if (RM || !from || !t || !from.getBoundingClientRect) return;
  const a = from.getBoundingClientRect(), b = t.getBoundingClientRect();
  const d = document.createElement('span'); d.className = 'fly';
  d.style.left = (a.left + a.width / 2 - 10) + 'px'; d.style.top = (a.top + a.height / 2 - 10) + 'px';
  document.body.append(d);
  if (!d.animate) { d.remove(); return; }
  const dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2);
  d.animate([{ transform: 'translate(0,0) scale(1)' }, { transform: `translate(${dx * .5}px,${dy - 90}px) scale(1.15)`, offset: .5 }, { transform: `translate(${dx}px,${dy}px) scale(.35)`, opacity: .4 }],
    { duration: 700, easing: 'cubic-bezier(.45,0,.25,1)' }).onfinish = () => d.remove();
}
const defItem = s => { const p = P[s]; return { slug: s, size: p.sizes[p.sel] || p.sizes[0], mat: p.mats[0], qty: 1, addons: [] }; };
let qvSlug = null;
function quickView(s) {
  const p = P[s]; if (!p) return; qvSlug = s;
  $('#qv-img').src = 'img/' + p.art + '.svg'; $('#qv-img').alt = p.n[0];
  $('#qv-fam').textContent = tr(p.f); $('#qv-h').textContent = tr(p.n); $('#qv-blurb').textContent = tr(p.b);
  $('#qv-meta').innerHTML = `<span class="tag">${esc(p.mat)}</span><span class="tag">${esc(p.size)}</span>`;
  $('#qv-sizes').innerHTML = p.sizes.map((z, i) => `<label class="${i === p.sel ? 'on' : ''}"><input class="sr" type="radio" name="qvsize" id="qvs-${i}" value="${esc(z)}"${i === p.sel ? ' checked' : ''}>${esc(z)}</label>`).join('');
  $('#qv-link').href = p.u; openDlg($('#qv'));
}
document.addEventListener('click', e => {
  const a = e.target.closest('[data-add]'); if (a) { addItem(defItem(a.dataset.add), a); return; }
  const q = e.target.closest('[data-qv]'); if (q) { quickView(q.dataset.qv); return; }
  if (e.target.closest('#qv-add') && qvSlug) { const it = defItem(qvSlug); const c = $('input[name=qvsize]:checked'); if (c) it.size = c.value; addItem(it, $('#qv-add')); closeDlg($('#qv')); return; }
  if (e.target.closest('[data-open-cart]')) { closeDlg(e.target.closest('dialog')); setCart(true); return; }
  if (e.target === cartEl || e.target.closest('[data-close-cart]')) { setCart(false); return; }
  const c = e.target.closest('[data-ci]');
  if (c) { const i = items[+c.dataset.ci]; if (!i) return; if (c.dataset.act === 'inc') i.qty = Math.min(500, i.qty + 1); if (c.dataset.act === 'dec') i.qty = Math.max(1, i.qty - 1); if (c.dataset.act === 'del') items.splice(+c.dataset.ci, 1); saveCart(); return; }
  if (e.target.closest('#cart-clear')) { items = []; saveCart(); }
});
document.addEventListener('keydown', e => { if (e.key === 'Escape' && cartEl && !cartEl.hidden) setCart(false); });
document.addEventListener('gw:lang', () => renderCart());

/* recently viewed */
function renderRecent(skip) {
  const box = $('#recent'), track = $('#recent-track'); if (!box || !track) return;
  const r = (store.get('gw-recent') || []).filter(s => P[s] && s !== skip).slice(0, 8);
  box.hidden = !r.length;
  track.innerHTML = r.map(s => { const p = P[s]; return `<article class="prod mini"><a class="art" href="${p.u}"><img src="img/${p.art}.svg" alt="" width="480" height="320" loading="lazy"></a><div class="txt"><h3><a href="${p.u}">${esc(tr(p.n))}</a></h3><span class="tag">${esc(p.size)}</span><button type="button" class="btn btn-o" data-add="${s}">${m('add')}</button></div></article>`; }).join('');
}
document.addEventListener('gw:lang', () => renderRecent(document.body.dataset.slug));

/* carousels */
$$('[data-car]').forEach(c => {
  const t = $('.car-track', c), pv = $('.prev', c), nx = $('.next', c);
  const go = d => t.scrollBy({ left: d * Math.max(260, t.clientWidth * .8), behavior: RM ? 'auto' : 'smooth' });
  pv.addEventListener('click', () => go(-1)); nx.addEventListener('click', () => go(1));
  t.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); } });
  const ends = () => { pv.disabled = t.scrollLeft < 8; nx.disabled = t.scrollLeft + t.clientWidth > t.scrollWidth - 8; };
  t.addEventListener('scroll', ends, { passive: true }); addEventListener('resize', ends); ends();
});

/* header shadow and scroll reveal */
const hdr = $('header.top');
addEventListener('scroll', () => { hdr && hdr.classList.toggle('scrolled', scrollY > 8); }, { passive: true });
if (!RM && 'IntersectionObserver' in window) {
  const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px' });
  $$('main .sec-head, main .cat, main .grid .prod, main .ind, main .how li, main .step, main .proj, main .mat, main .figs>div, main .faq details, main .reach .wrap>div, main .split>div, main .cta-band .wrap>div, main .s-txt, main .notice').forEach(el => {
    const sib = el.parentNode ? [...el.parentNode.children].indexOf(el) : 0;
    el.classList.add('rv'); el.style.setProperty('--d', (Math.min(sib, 5) * 70) + 'ms'); io.observe(el);
  });
}
renderCart();

/* chat panel, share, back to top, area calculator */
const chat = $('#chat'), chatOpen = $('#chat-open');
const setChat = open => { if (!chat) return; chat.hidden = !open; chatOpen.setAttribute('aria-expanded', String(open)); if (open) $('#chat-x').focus(); };
chatOpen?.addEventListener('click', () => setChat(chat.hidden));
$('#chat-x')?.addEventListener('click', () => { setChat(false); chatOpen.focus(); });
chat?.addEventListener('click', e => { if (e.target.closest('[data-wa]')) setChat(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && chat && !chat.hidden) setChat(false); });
document.addEventListener('click', e => {
  const s = e.target.closest('[data-share]'); if (!s) return;
  let link = ''; try { if (window.top === window && /^https:/.test(location.href)) link = '\n' + location.href.split('#')[0]; } catch (err) {}
  const txt = 'Godawari Enterprises, Nagpur: ' + s.dataset.share + link;
  $('#wa-msg').textContent = txt; $('#wa-open').href = 'https://wa.me/?text=' + encodeURIComponent(txt); openDlg($('#wa-dlg'));
});
const top = $('#totop');
if (top) { addEventListener('scroll', () => { top.hidden = scrollY < 900; }, { passive: true }); top.addEventListener('click', () => scrollTo({ top: 0, behavior: RM ? 'auto' : 'smooth' })); }
const cl = $('#cl'), cw2 = $('#cw'), cu = $('#cu');
if (cl) {
  const area = () => { const l = parseFloat(cl.value) || 0, w = parseFloat(cw2.value) || 0, a = l * w; const ft = cu.value === 'ft' ? a : a * 10.7639, mm = cu.value === 'm' ? a : a / 10.7639; $('#ca-ft').textContent = Math.round(ft).toLocaleString('en-IN'); $('#ca-m').textContent = Math.round(mm).toLocaleString('en-IN'); return { l, w, u: cu.value, ft: Math.round(ft) }; };
  [cl, cw2, cu].forEach(x => x.addEventListener('input', area)); cu.addEventListener('change', area); area();
  $('#calc-go').addEventListener('click', () => { const a = area(); store.set('gw-area', a); const k = document.body.dataset.svc; location.href = 'quote.html' + (k ? '#' + k : ''); });
}

/* ================= page: products ================= */
if (page === 'products') {
  const grid = $('#grid'), cards = $$('.prod', grid), boxes = $$('.filters input[data-f]');
  const q = $('#q'), sort = $('#sort'), panel = $('#filters'), openB = $('#f-open');
  const sizeNum = c => { const n = parseFloat(c.dataset.size); return isNaN(n) ? 999 : n; };
  const nameOf = c => $('h3', c).textContent;
  const orig = cards.slice();
  function run() {
    const sel = {};
    boxes.forEach(b => { if (b.checked) (sel[b.dataset.f] = sel[b.dataset.f] || []).push(b.value); });
    const terms = q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let n = 0;
    cards.forEach(c => {
      const okF = Object.entries(sel).every(([k, v]) => v.includes(c.dataset[k]));
      const hay = (c.textContent + ' ' + c.dataset.fam + ' ' + c.dataset.mat + ' ' + c.dataset.use).toLowerCase();
      const okQ = terms.every(t => hay.includes(t));
      c.hidden = !(okF && okQ); if (!c.hidden) n++;
    });
    $('#res').textContent = n === 1 ? m('product1') : m('products', n);
    $('#f-n').textContent = n;
    $('#empty').hidden = n > 0;
    const chips = boxes.filter(b => b.checked).map(b => {
      const s = document.createElement('button'); s.type = 'button'; s.className = 'fchip';
      s.innerHTML = b.parentNode.querySelector('.lbl').innerHTML; s.setAttribute('aria-label', 'Remove filter ' + b.parentNode.querySelector('.lbl').textContent);
      s.addEventListener('click', () => { b.checked = false; run(); }); return s;
    });
    $('#fchips').replaceChildren(...chips);
    const cnt = chips.length; $('#f-count').hidden = !cnt; $('#f-count').textContent = cnt;
    $('#f-clear').hidden = !cnt && !terms.length;
    const fam = sel.fam && sel.fam.length === 1 ? sel.fam[0] : '';
    if (fam) history.replaceState(null, '', '#' + fam); else if (location.hash) history.replaceState(null, '', location.pathname + location.search);
  }
  function doSort() {
    const v = sort.value; let list = orig.slice();
    if (v === 'top') list.sort((a, b) => b.dataset.top - a.dataset.top);
    if (v === 'small') list.sort((a, b) => sizeNum(a) - sizeNum(b));
    if (v === 'large') list.sort((a, b) => sizeNum(b) - sizeNum(a));
    if (v === 'az') list.sort((a, b) => nameOf(a).localeCompare(nameOf(b)));
    grid.append(...list);
  }
  const clear = () => { boxes.forEach(b => { b.checked = false; }); q.value = ''; run(); };
  boxes.forEach(b => b.addEventListener('change', run));
  q.addEventListener('input', run);
  sort.addEventListener('change', doSort);
  $('#f-clear').addEventListener('click', clear);
  $('#f-clear2').addEventListener('click', clear);
  const setPanel = open => { panel.classList.toggle('open', open); openB.setAttribute('aria-expanded', String(open)); document.body.style.overflow = open ? 'hidden' : ''; if (open) $('#f-close').focus(); else openB.focus(); };
  openB.addEventListener('click', () => setPanel(true));
  $('#f-close').addEventListener('click', () => setPanel(false));
  $('#f-apply').addEventListener('click', () => setPanel(false));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && panel.classList.contains('open')) setPanel(false); });
  const applyHash = () => { const h = decodeURIComponent(location.hash.slice(1)); const b = boxes.find(x => x.dataset.f === 'fam' && x.value === h); if (b) { boxes.forEach(x => { x.checked = false; }); b.checked = true; } run(); };
  window.addEventListener('hashchange', applyHash);
  applyHash(); doSort();
  document.addEventListener('gw:lang', run);

  /* compare */
  const cmpIns = $$('.cmp-in'), bar = $('#cmpbar');
  const picked = () => cmpIns.filter(i => i.checked);
  function cmpUpdate() {
    const n = picked().length; bar.hidden = n === 0; $('#cmp-n').textContent = m('cmpN', n);
    $('#cmp-go').disabled = n < 2; cmpIns.forEach(i => { i.disabled = !i.checked && n >= 3; });
  }
  cmpIns.forEach(i => i.addEventListener('change', cmpUpdate));
  $('#cmp-clear').addEventListener('click', () => { cmpIns.forEach(i => { i.checked = false; }); cmpUpdate(); });
  $('#cmp-go').addEventListener('click', () => {
    const cs = picked().map(i => i.closest('.prod'));
    const row = (label, f) => '<tr><th scope="row">' + label + '</th>' + cs.map(c => '<td>' + f(c) + '</td>').join('') + '</tr>';
    $('#cmp-t').innerHTML = '<thead><tr><th></th>' + cs.map(c => '<th scope="col">' + $('h3', c).innerHTML + '</th>').join('') + '</tr></thead><tbody>' +
      row('Type', c => $('.tag', c).innerHTML) + row('Material', c => c.dataset.mat) + row('Size', c => $('.tag.sz', c).innerHTML) +
      row('Starting price', c => '<span class="tbc">to confirm</span>') +
      row('', c => '<a class="btn btn-t" href="' + $('h3 a', c).getAttribute('href') + '">Details</a>') + '</tbody>';
    openDlg($('#cmp-dlg'));
  });
  document.addEventListener('gw:lang', cmpUpdate);
  cmpUpdate();
  const vbs = $$('[data-view]');
  const setView = v => { grid.classList.toggle('list', v === 'list'); vbs.forEach(b => { const on = b.dataset.view === v; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); }); store.set('gw-view', v); };
  vbs.forEach(b => b.addEventListener('click', () => setView(b.dataset.view)));
  setView(store.get('gw-view') || 'grid');
  renderRecent();
}

/* ================= page: product ================= */
if (page === 'product') {
  const b = document.body;
  const sizeIn = () => $('.seg[data-g=size] input:checked'), matIn = () => $('.seg[data-g=mat] input:checked');
  const adds = $$('.addons input'), qty = $('#qty'), cw = $('#custom-wrap'), cs = $('#custom-size');
  const sel = () => ({
    slug: b.dataset.slug, name: b.dataset.name, fam: b.dataset.fam,
    size: sizeIn().value === 'Custom' ? 'Custom: ' + (cs.value.trim() || 'to discuss') : sizeIn().value,
    mat: matIn().value, addons: adds.filter(i => i.checked).map(i => i.value), qty: V.qty(qty.value) ? +qty.value : 1
  });
  function sum() {
    cw.hidden = sizeIn().value !== 'Custom';
    const s = sel(), a = s.addons.length;
    const st = [s.size, s.mat, a === 1 ? m('addon1') : m('addons', a)].concat(s.qty > 1 ? [m('qty', s.qty)] : []).join(' · ');
    $('#selsum').textContent = st; $$('[data-selsum]').forEach(e => { e.textContent = st; });
    check(qty, V.qty(qty.value), 'eQty');
  }
  summary = () => { const s = sel(); return 'Product: ' + s.name + '\nSize: ' + s.size + '\nMaterial: ' + s.mat + '\nAdd-ons: ' + (s.addons.join(', ') || 'none') + '\nQuantity: ' + s.qty; };
  $$('.seg input,.addons input').forEach(i => i.addEventListener('change', sum));
  qty.addEventListener('input', sum); cs.addEventListener('input', sum);
  $$('.stepper button').forEach(x => x.addEventListener('click', () => { const v = Math.min(500, Math.max(1, (parseInt(qty.value, 10) || 1) + +x.dataset.q)); qty.value = v; sum(); }));
  $('#to-quote').addEventListener('click', () => { if (!V.qty(qty.value)) { qty.focus(); return; } store.set('gw-sel', sel()); location.href = 'quote.html'; });
  /* gallery */
  $$('.thumbs .th[data-img]').forEach(t => t.addEventListener('click', () => {
    $('#g-main').src = t.dataset.img;
    $$('.thumbs .th[data-img]').forEach(x => { x.classList.toggle('on', x === t); x.setAttribute('aria-pressed', String(x === t)); });
  }));
  /* tabs */
  const tabs = $$('[role=tab]');
  const pick = t => { tabs.forEach(x => { const on = x === t; x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1; document.getElementById(x.getAttribute('aria-controls')).hidden = !on; }); };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => pick(t));
    t.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { const n = tabs[(i + d + tabs.length) % tabs.length]; pick(n); n.focus(); } });
  });
  const addSel = from => { if (!V.qty(qty.value)) { qty.focus(); return; } const s = sel(); addItem({ slug: s.slug, size: s.size, mat: s.mat, qty: s.qty, addons: s.addons }, from); };
  $('#pd-add').addEventListener('click', () => addSel($('#pd-add')));
  $$('[data-pd-add]').forEach(x => x.addEventListener('click', () => addSel(x)));
  const pbar = $('#pbar'), qb = $('.quote-box');
  if (pbar && qb && 'IntersectionObserver' in window) new IntersectionObserver(([en]) => { pbar.classList.toggle('show', !en.isIntersecting && en.boundingClientRect.top < 0); }).observe(qb);
  const rec = (store.get('gw-recent') || []).filter(s => s !== b.dataset.slug); rec.unshift(b.dataset.slug); store.set('gw-recent', rec.slice(0, 9));
  renderRecent(b.dataset.slug);
  sum(); document.addEventListener('gw:lang', sum);
}

/* ================= page: quote ================= */
if (page === 'quote') {
  const f = $('#qform'), steps = $$('.qstep', f), prog = $$('#prog li'), back = $('#q-back'), next = $('#q-next'), send = $('#q-send');
  let cur = 1, reached = 1;
  const val = id => document.getElementById(id).value;
  const radio = n => $(`input[name="${n}"]:checked`, f);
  const sizeSel = $('#q-size'), cWrap = $('#q-custom-wrap');
  const syncCustom = () => { cWrap.hidden = sizeSel.value !== 'Custom size'; };
  sizeSel.addEventListener('change', syncCustom);
  $('#q-date').min = todayISO();
  /* prefill from a product page, or from #visit / #tender */
  const pre = store.get('gw-sel');
  if (pre && pre.fam) {
    const t = document.getElementById('pt-' + ((window.GW_F2S || {})[pre.fam] || pre.fam)); if (t) { t.checked = true; syncRadios('ptype'); }
    $('#q-prod').value = pre.name || '';
    const sz = (pre.size || '').startsWith('Custom') ? 'Custom size' : pre.size;
    if ([...sizeSel.options].some(o => o.value === sz)) sizeSel.value = sz;
    if (sz === 'Custom size') $('#q-custom').value = pre.size.replace(/^Custom:\s*/, '').replace('to discuss', '');
    else if (pre.size && ![...sizeSel.options].some(o => o.value === pre.size)) { sizeSel.value = 'Custom size'; $('#q-custom').value = pre.size; }
    $('#q-qty').value = pre.qty || 1;
    const mt = document.getElementById('qm-' + pre.mat); if (mt) { mt.checked = true; syncRadios('qmat'); }
    const map = { 'Electrical fitting': 0, 'Split AC': 1, 'Office furniture': 2, 'Attached washroom': 3, 'Insulated walls': 4, 'Transport to site': 5 };
    (pre.addons || []).forEach(a => { const i = map[a]; if (i !== undefined) $('#qa-' + i).checked = true; });
    const extra = (pre.addons || []).filter(a => map[a] === undefined);
    if (extra.length) $('#q-note').value = 'Add-ons: ' + extra.join(', ');
    store.del('gw-sel');
  }
  window.quoteCart = () => {
    const box = $('#qcart'); box.hidden = !items.length;
    $('#qcart-list').innerHTML = items.map(i => `<li>${esc(tr(P[i.slug].n))} <span>${esc(i.size)} · ${esc(i.mat)} · qty ${i.qty}</span></li>`).join('');
  };
  quoteCart();
  if (items.length && !radio('ptype')) { const t = document.getElementById('pt-' + ((window.GW_F2S || {})[P[items[0].slug].fam] || '')); if (t) { t.checked = true; syncRadios('ptype'); } }
  { const t = location.hash.length > 1 && document.getElementById('pt-' + location.hash.slice(1)); if (t && t.name === 'ptype') { t.checked = true; syncRadios('ptype'); sizeSel.value = 'As per drawing'; } }
  { const ar = store.get('gw-area'); if (ar && ar.l && ar.w) { sizeSel.value = 'Custom size'; $('#q-custom').value = ar.l + ' × ' + ar.w + ' ' + ar.u + ' (about ' + ar.ft.toLocaleString('en-IN') + ' sq ft)'; store.del('gw-area'); } }
  if (location.hash === '#visit') $('#q-note').value = 'I would like to visit the factory.';
  if (location.hash === '#tender') $('#q-note').value = 'Tender or government supply. Tender number: ';
  syncCustom();

  const rules = {
    1: () => { const ok = !!radio('ptype'); const t = $('.ptiles', f); t.setAttribute('aria-invalid', String(!ok)); $('#pt-e').textContent = ok ? '' : m('eType'); $('#pt-e').dataset.k = ok ? '' : 'eType'; return ok ? [] : [t]; },
    2: () => { const bad = []; if (!check($('#q-qty'), V.qty(val('q-qty')), 'eQty')) bad.push($('#q-qty'));
      if (!cWrap.hidden && !check($('#q-custom'), val('q-custom').trim().length > 1, 'eCustom')) bad.push($('#q-custom')); return bad; },
    3: () => { const bad = []; if (!check($('#q-city'), V.city(val('q-city')), 'eCity')) bad.push($('#q-city'));
      if (!check($('#q-pin'), V.pin(val('q-pin')), 'ePin')) bad.push($('#q-pin'));
      if (!check($('#q-date'), V.date(val('q-date')), 'eDate')) bad.push($('#q-date')); return bad; },
    4: () => { const bad = []; if (!check($('#q-name'), V.name(val('q-name')), 'eName')) bad.push($('#q-name'));
      if (!check($('#q-mob'), V.mob(val('q-mob')), 'eMob')) bad.push($('#q-mob'));
      if (!check($('#q-mail'), V.mail(val('q-mail')), 'eMail')) bad.push($('#q-mail')); return bad; },
    5: () => []
  };
  const data = () => {
    const t = radio('ptype');
    const adds = $$('.addons input:checked', f).map(i => i.value);
    const size = sizeSel.value === 'Custom size' ? 'Custom: ' + val('q-custom').trim() : sizeSel.value;
    return [
      ...(items.length ? [[1, 'Enquiry list', forms.cart()]] : []),
      [1, 'Need', (t ? t.dataset.name : '-') + (val('q-prod').trim() ? '\n' + val('q-prod').trim() : '')],
      [2, 'Size and quantity', size + ' · qty ' + val('q-qty')],
      [2, 'Material', radio('qmat') ? radio('qmat').value : 'Not chosen'],
      [2, 'Add-ons', adds.join(', ') || 'None'],
      [2, 'Buy or rent', radio('qbuy').value],
      [3, 'Site', val('q-city').trim() + (val('q-pin').trim() ? ' ' + val('q-pin').trim() : '')],
      [3, 'Needed by', val('q-date') ? new Date(val('q-date') + 'T00:00').toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }) : 'Not given'],
      [3, 'Crane access', radio('qcrane').value],
      [3, 'Notes', val('q-note').trim() || '-'],
      [4, 'Name', val('q-name').trim() + (val('q-co').trim() ? ', ' + val('q-co').trim() : '')],
      [4, 'Mobile', val('q-mob').trim()],
      [4, 'Email', val('q-mail').trim() || '-'],
      [4, 'Reply by', radio('qreply').value]
    ];
  };
  forms.qform = () => data().filter(([, , v]) => v && v !== '-' && v !== 'Not given' && v.trim() !== '·  qty').map(([, k, v]) => k + ': ' + v.replace(/\n/g, ', ')).join('\n');
  function review() {
    const esc = s => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    $('#review').innerHTML = data().map(([s, k, v]) => `<dt>${k}</dt><dd>${esc(v)}</dd><dd class="ed"><button type="button" class="linkbtn" data-go="${s}">${m('edit')}</button></dd>`).join('');
  }
  function show(n, focus = true) {
    n = Math.min(5, Math.max(1, n || 1));
    cur = n; reached = Math.max(reached, n);
    steps.forEach(s => { s.hidden = +s.dataset.step !== n; });
    prog.forEach((li, i) => { const k = i + 1; li.classList.toggle('on', k === n); li.classList.toggle('done', k < reached && k !== n || (k < n)); $('button', li).disabled = k > reached || k === n; $('button', li).setAttribute('aria-current', k === n ? 'step' : 'false'); });
    back.hidden = n === 1; next.hidden = n === 5; send.hidden = n !== 5;
    if (n === 5) review();
    $('#q-live').textContent = m('stepOf', n);
    if (focus) { const h = $('.qstep:not([hidden]) legend h2', f); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); } f.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
  }
  function tryGo(n) {
    for (let s = 1; s < Math.min(n, 5); s++) { const bad = rules[s](); if (bad.length) { show(s); setTimeout(() => (bad[0].querySelector ? (bad[0].querySelector('input') || bad[0]) : bad[0]).focus(), 30); return false; } }
    show(n); return true;
  }
  next.addEventListener('click', () => tryGo(cur + 1));
  back.addEventListener('click', () => show(cur - 1));
  f.addEventListener('click', e => { const g = e.target.closest('[data-go]'); if (g && !g.disabled) tryGo(+g.dataset.go); });
  f.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.tagName === 'INPUT' && cur < 5) { e.preventDefault(); tryGo(cur + 1); } });
  /* live re-check once a field has shown an error */
  f.addEventListener('input', e => { if (e.target.getAttribute('aria-invalid') === 'true') rules[cur](); });
  f.addEventListener('change', e => { if (e.target.name === 'ptype') rules[1](); });
  f.addEventListener('submit', e => {
    e.preventDefault();
    if (!tryGo(5)) return;
    $('#q-ref').textContent = 'TEST-' + Date.now().toString(36).toUpperCase().slice(-6);
    steps.forEach(s => { s.hidden = true; }); $('.wiz', f).hidden = true; $('#prog').hidden = true;
    $('#q-done').hidden = false; $('#q-done').focus();
  });
  $('#q-again').addEventListener('click', () => {
    f.reset(); ['ptype', 'qmat', 'qbuy', 'qcrane', 'qreply'].forEach(syncRadios); $$('[aria-invalid]', f).forEach(x => x.removeAttribute('aria-invalid')); $$('.err', f).forEach(x => { x.textContent = ''; x.dataset.k = ''; });
    $('#q-done').hidden = true; $('.wiz', f).hidden = false; $('#prog').hidden = false; reached = 1; syncCustom(); show(1);
  });
  show(1, false);
}

/* ================= page: contact ================= */
if (page === 'contact') {
  const f = $('#cform');
  forms.cform = () => ['Name: ' + $('#c-name').value.trim(), 'Mobile: ' + $('#c-mob').value.trim(), 'About: ' + $('#c-topic').value, 'Message: ' + $('#c-msg').value.trim()].filter(l => !/:\s*$/.test(l)).join('\n');
  const all = () => [check($('#c-name'), V.name($('#c-name').value), 'eName'), check($('#c-mob'), V.mob($('#c-mob').value), 'eMob'), check($('#c-msg'), V.msg($('#c-msg').value), 'eMsg')];
  f.addEventListener('input', e => { if (e.target.getAttribute('aria-invalid') === 'true') all(); });
  f.addEventListener('submit', e => {
    e.preventDefault(); const r = all();
    if (r.includes(false)) { $('[aria-invalid=true]', f).focus(); return; }
    $('#c-ok').hidden = false; $('#c-ok').focus(); f.reset(); $$('[aria-invalid]', f).forEach(x => x.removeAttribute('aria-invalid'));
  });
}

/* ================= page: projects ================= */
if (page === 'projects') {
  const chips = $$('[data-pf]'), cards = $$('#pgrid .proj');
  chips.forEach(c => c.addEventListener('click', () => {
    chips.forEach(x => { const on = x === c; x.classList.toggle('on', on); x.setAttribute('aria-pressed', String(on)); });
    cards.forEach(p => { p.hidden = c.dataset.pf !== 'all' && p.dataset.fam !== c.dataset.pf; });
  }));
  $$('[data-lb]').forEach(b => b.addEventListener('click', () => { $('#lb-img').src = b.dataset.lb; $('#lb-img').alt = b.dataset.cap; $('#lb-cap').textContent = b.dataset.cap + ' (sample layout, real photo to come)'; openDlg($('#lb')); }));
}

/* ================= page: faq ================= */
if (page === 'faq') {
  const q = $('#fq'), items = $$('.fgroup details');
  q.addEventListener('input', () => {
    const t = q.value.trim().toLowerCase(); let n = 0;
    items.forEach(d => { const ok = !t || d.textContent.toLowerCase().includes(t); d.hidden = !ok; if (ok) n++; if (t && ok) d.open = true; });
    $$('.fgroup').forEach(g => { g.hidden = !$$('details', g).some(d => !d.hidden); });
    $('#fq-res').textContent = t ? m('faqN', n) : '';
  });
}
}
