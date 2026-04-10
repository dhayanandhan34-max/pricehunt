// ============================================================
//   PriceHunt - Frontend Logic
//   FILE    : script.js
//   PURPOSE : All JavaScript — talks to backend, builds UI
//   NOTE    : Backend (app.py) must be running on port 5000
// ============================================================

const API = "http://localhost:5000/api";

const SS = {
  "Amazon":      { icon: "📦", color: "#ff9900" },
  "Flipkart":    { icon: "🛒", color: "#2874f0" },
  "Meesho":      { icon: "🛍️", color: "#f43397" },
  "Myntra":      { icon: "👗", color: "#ff3f6c" },
  "Croma":       { icon: "🖥️", color: "#67ae3f" },
  "Snapdeal":    { icon: "⚡", color: "#e40046" },
  "Ajio":        { icon: "🧢", color: "#8b5cf6" },
  "Nykaa":       { icon: "💄", color: "#fc0fc0" },
  "Local Store": { icon: "🏪", color: "#7c3aed" },
};

const STORES = Object.keys(SS);
const fmt = n => "₹" + n.toLocaleString('en-IN');
let currentResults = [], activeIdx = -1;

// ── AUTOCOMPLETE ─────────────────────────────────────────
async function onType() {
  const q = document.getElementById('searchInput').value.trim();
  const box = document.getElementById('suggestions');
  activeIdx = -1;
  if (q.length < 1) { box.style.display = 'none'; return; }

  try {
    const res  = await fetch(`${API}/suggestions?q=${encodeURIComponent(q)}`);
    const data = await res.json();
    if (!data.success || !data.suggestions.length) { box.style.display = 'none'; return; }

    const grouped = {};
    data.suggestions.forEach(p => {
      if (!grouped[p.category]) grouped[p.category] = [];
      grouped[p.category].push(p);
    });

    let html = '';
    for (const [cat, items] of Object.entries(grouped)) {
      html += `<div class="sugg-divider">${cat}</div>`;
      items.forEach(p => {
        const hi = p.name.replace(new RegExp(`(${q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')})`, 'gi'), '<b>$1</b>');
        html += `<div class="sugg-item" onclick="selectSugg(${p.id})" data-id="${p.id}">
          <div class="sugg-emoji">${p.emoji}</div>
          <div class="sugg-info">
            <div class="sugg-name">${hi}</div>
            <div class="sugg-brand">by ${p.brand} · ${p.category}</div>
          </div>
          ${p.min_price ? `<div class="sugg-price">from ${fmt(p.min_price)}</div>` : ''}
        </div>`;
      });
    }
    box.innerHTML = html;
    box.style.display = 'block';
  } catch (err) {
    box.innerHTML = `<div class="sugg-divider" style="color:red;">⚠️ Backend not running! Run: python app.py</div>`;
    box.style.display = 'block';
  }
}

// ── KEYBOARD NAVIGATION ──────────────────────────────────
function onKey(e) {
  const box   = document.getElementById('suggestions');
  const items = box.querySelectorAll('.sugg-item');
  if (!items.length) { if (e.key === 'Enter') doSearch(); return; }
  if (e.key === 'ArrowDown')  { e.preventDefault(); activeIdx = Math.min(activeIdx + 1, items.length - 1); }
  else if (e.key === 'ArrowUp')   { e.preventDefault(); activeIdx = Math.max(activeIdx - 1, -1); }
  else if (e.key === 'Enter') {
    if (activeIdx >= 0 && items[activeIdx]) selectSugg(parseInt(items[activeIdx].dataset.id));
    else doSearch();
    return;
  } else if (e.key === 'Escape') { box.style.display = 'none'; return; }
  items.forEach((el, i) => el.classList.toggle('act', i === activeIdx));
  if (activeIdx >= 0) items[activeIdx]?.scrollIntoView({ block: 'nearest' });
}

async function selectSugg(id) {
  document.getElementById('suggestions').style.display = 'none';
  showLoading();
  try {
    const res  = await fetch(`${API}/product/${id}`);
    const data = await res.json();
    if (data.success) {
      document.getElementById('searchInput').value = data.product.name;
      currentResults = [data.product];
      renderAll();
    }
  } catch { showError(); }
}

document.addEventListener('click', e => {
  if (!e.target.closest('.nav-search-inner')) document.getElementById('suggestions').style.display = 'none';
});

// ── SEARCH ────────────────────────────────────────────────
async function doSearch() {
  document.getElementById('suggestions').style.display = 'none';
  const q = document.getElementById('searchInput').value.trim();
  if (!q) return;
  showLoading();
  try {
    const res  = await fetch(`${API}/search?q=${encodeURIComponent(q)}`);
    const data = await res.json();
    if (data.success) { currentResults = data.products; renderAll(); }
    else showError(data.message);
  } catch { showError("Cannot connect to backend. Make sure app.py is running!"); }
}

function qs(term) { document.getElementById('searchInput').value = term; doSearch(); }

// ── RENDER ────────────────────────────────────────────────
function renderAll() {
  hideLoading();
  document.getElementById('emptyState').style.display = 'none';
  document.getElementById('sidebar').style.display    = 'block';
  document.getElementById('resultArea').style.display = 'block';

  if (!currentResults.length) {
    document.getElementById('resultArea').innerHTML = `
      <span class="back-link" onclick="goBack()">← Back to search</span>
      <div class="not-found">
        <div style="font-size:2.5rem;margin-bottom:10px">😕</div>
        <h3>No results found</h3>
        <p style="color:#888;margin-top:6px">Try: iPhone, Samsung, Nike, boAt, Laptop, Kurta, Lipstick, Watch</p>
      </div>`;
    return;
  }

  const brands = [...new Set(currentResults.map(p => p.brand))];
  document.getElementById('storeChks').innerHTML = STORES.map(s =>
    `<label class="chk-item"><input type="checkbox" class="fStore" value="${s}" checked/>${SS[s].icon} ${s}</label>`
  ).join('');
  document.getElementById('brandChks').innerHTML = brands.map(b =>
    `<label class="chk-item"><input type="checkbox" class="fBrand" value="${b}" checked/>${b}</label>`
  ).join('');

  applyFilters();
}

// ── FILTERS ───────────────────────────────────────────────
function applyFilters() {
  const minP = parseFloat(document.getElementById('fMin')?.value) || 0;
  const maxP = parseFloat(document.getElementById('fMax')?.value) || Infinity;
  const minR = parseFloat(document.querySelector('input[name="fR"]:checked')?.value) || 0;
  const chkS = [...document.querySelectorAll('.fStore:checked')].map(e => e.value);
  const chkB = [...document.querySelectorAll('.fBrand:checked')].map(e => e.value);
  const sort = document.getElementById('sortSel')?.value || 'rel';

  let f = currentResults.filter(p => {
    if (!chkB.includes(p.brand)) return false;
    if (p.rating < minR) return false;
    const sp = chkS.map(s => p.stores[s]).filter(v => v);
    if (!sp.length) return false;
    const min = Math.min(...sp);
    return min >= minP && min <= maxP;
  });

  const getMin = p => { const sp = chkS.map(s => p.stores[s]).filter(v => v); return sp.length ? Math.min(...sp) : Infinity; };
  if (sort === 'pl')  f.sort((a, b) => getMin(a) - getMin(b));
  if (sort === 'ph')  f.sort((a, b) => getMin(b) - getMin(a));
  if (sort === 'rat') f.sort((a, b) => b.rating - a.rating);

  const q = document.getElementById('searchInput').value;
  document.getElementById('resultArea').innerHTML = `
    <span class="back-link" onclick="goBack()">← Back to search</span>
    <div class="results-bar">
      <div class="results-bar-left">1–${f.length} of <b>${f.length} results</b> for "<b>${q}</b>"</div>
      <div class="sort-row">Sort by:
        <select class="sort-sel" id="sortSel" onchange="applyFilters()">
          <option value="rel">Featured</option>
          <option value="pl">Price: Low to High</option>
          <option value="ph">Price: High to Low</option>
          <option value="rat">Avg. Customer Review</option>
        </select>
      </div>
    </div>
    ${f.length
      ? f.map((p, i) => buildCard(p, chkS, i)).join('')
      : `<div class="not-found"><h3>No products match filters</h3><p style="color:#888;margin-top:6px">Try adjusting the filters on the left</p></div>`
    }`;
}

// ── PRODUCT CARD ──────────────────────────────────────────
function buildCard(p, chkS, i) {
  const avail = chkS.map(s => ({ name: s, price: p.stores[s] })).filter(x => x.price);
  if (!avail.length) return '';
  avail.sort((a, b) => a.price - b.price);
  const best    = avail[0];
  const mostExp = avail[avail.length - 1];
  const savings = mostExp.price - best.price;

  const rows = STORES.map(s => {
    if (!chkS.includes(s)) return '';
    const price  = p.stores[s];
    const st     = SS[s];
    const isBest = price && price === best.price;
    const del    = (p.delivery && p.delivery[s]) || '';
    if (!price) return `
      <tr class="na-row">
        <td><div class="store-icon-cell"><span>${st.icon}</span><span>${s}</span></div></td>
        <td><span class="na-text">Not available</span></td>
        <td>—</td><td>—</td>
      </tr>`;
    const diff = price - best.price;
    return `
      <tr class="${isBest ? 'best-row' : ''}">
        <td><div class="store-icon-cell"><span>${st.icon}</span><span style="color:${st.color}">${s}</span>${isBest ? '<span class="best-badge">Best</span>' : ''}</div></td>
        <td><span class="price-cell ${isBest ? 'best-price' : ''}">${fmt(price)}</span></td>
        <td><span class="savings-cell ${isBest ? 'save' : 'more'}">${isBest ? '✓ Cheapest' : '+' + fmt(diff) + ' more'}</span></td>
        <td><span class="delivery-cell">${del || '—'}</span></td>
      </tr>`;
  }).join('');

  return `
    <div class="product-card">
      <div class="prod-img-box">${p.emoji}</div>
      <div class="prod-info">
        <div class="prod-name">${p.name}</div>
        <div class="prod-brand">by <b>${p.brand}</b> · ${p.category}</div>
        <div class="star-row">
          <span class="star-val">${'★'.repeat(Math.floor(p.rating))}${'☆'.repeat(5 - Math.floor(p.rating))}</span>
          <span class="star-num">${p.rating}</span>
          <span class="review-ct">(${p.reviews.toLocaleString('en-IN')} ratings)</span>
        </div>
        <div class="best-deal-box">
          <div class="bd-price">${fmt(best.price)}</div>
          <div class="bd-store">✅ Best on ${best.name}</div>
          ${savings > 0 ? `<div class="bd-save">Save ${fmt(savings)} vs most expensive</div>` : ''}
        </div>
        <div class="compare-title">Price Comparison across all stores</div>
        <table class="store-table">
          <tr><th>Store</th><th>Price</th><th>vs Best Deal</th><th>Delivery</th></tr>
          ${rows}
        </table>
      </div>
    </div>`;
}

// ── HELPERS ───────────────────────────────────────────────
function showLoading() {
  document.getElementById('emptyState').style.display    = 'none';
  document.getElementById('loadingState').style.display  = 'block';
  document.getElementById('resultArea').style.display    = 'none';
  document.getElementById('sidebar').style.display       = 'none';
}
function hideLoading() {
  document.getElementById('loadingState').style.display = 'none';
}
function showError(msg = "Backend not running! Open terminal and run: python app.py") {
  hideLoading();
  document.getElementById('resultArea').style.display = 'block';
  document.getElementById('resultArea').innerHTML = `
    <div class="not-found">
      <div style="font-size:2rem;margin-bottom:10px">⚠️</div>
      <h3>Connection Error</h3>
      <p style="color:#c00;margin-top:6px">${msg}</p>
    </div>`;
}
function clearFilters() {
  document.getElementById('fMin').value = '';
  document.getElementById('fMax').value = '';
  document.querySelector('input[name="fR"][value="0"]').checked = true;
  document.querySelectorAll('.fStore').forEach(e => e.checked = true);
  document.querySelectorAll('.fBrand').forEach(e => e.checked = true);
  applyFilters();
}
function goBack() {
  document.getElementById('resultArea').style.display = 'none';
  document.getElementById('emptyState').style.display = 'block';
  document.getElementById('sidebar').style.display    = 'none';
  document.getElementById('searchInput').value = '';
  document.getElementById('suggestions').style.display = 'none';
  currentResults = [];
  window.scrollTo({ top: 0, behavior: 'smooth' });
}
