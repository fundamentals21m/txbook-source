/* ── Shared Crypto Utilities ────────────────────────────────
   SHA-256 (Web Crypto API), RIPEMD-160, Base58Check, hex helpers.
   Used by all txbook interactive tools that perform live hashing.
   ─────────────────────────────────────────────────────────── */

function hexToBytes(hex) {
  hex = hex.replace(/\s/g, '');
  const bytes = new Uint8Array(hex.length / 2);
  for (let i = 0; i < bytes.length; i++) bytes[i] = parseInt(hex.substr(i * 2, 2), 16);
  return bytes;
}

function bytesToHex(bytes) {
  return Array.from(bytes).map(b => b.toString(16).padStart(2, '0')).join('');
}

function formatHex(hex, groupSize) {
  groupSize = groupSize || 4;
  let out = '';
  for (let i = 0; i < hex.length; i += 2) {
    if (i > 0 && (i / 2) % groupSize === 0) out += ' ';
    out += hex.substr(i, 2);
  }
  return out;
}

async function sha256(bytes) {
  const buf = await crypto.subtle.digest('SHA-256', bytes);
  return new Uint8Array(buf);
}

function ripemd160(bytes) {
  function rotl(x, n) { return ((x << n) | (x >>> (32 - n))) >>> 0; }
  const FL = [
    (x,y,z) => (x ^ y ^ z) >>> 0,
    (x,y,z) => ((x & y) | (~x & z)) >>> 0,
    (x,y,z) => ((x | ~y) ^ z) >>> 0,
    (x,y,z) => ((x & z) | (y & ~z)) >>> 0,
    (x,y,z) => (x ^ (y | ~z)) >>> 0
  ];
  const FR = [FL[4], FL[3], FL[2], FL[1], FL[0]];
  const KL = [0, 0x5a827999, 0x6ed9eba1, 0x8f1bbcdc, 0xa953fd4e];
  const KR = [0x50a28be6, 0x5c4dd124, 0x6d703ef3, 0x7a6d76e9, 0];
  const RL = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,7,4,13,1,10,6,15,3,12,0,9,5,2,14,11,8,3,10,14,4,9,15,8,1,2,7,0,6,13,11,5,12,1,9,11,10,0,8,12,4,13,3,7,15,14,5,6,2,4,0,5,9,7,12,2,10,14,1,3,8,11,6,15,13];
  const RR = [5,14,7,0,9,2,11,4,13,6,15,8,1,10,3,12,6,11,3,7,0,13,5,10,14,15,8,12,4,9,1,2,15,5,1,3,7,14,6,9,11,8,12,2,10,0,4,13,8,6,4,1,3,11,15,0,5,12,2,13,9,7,10,14,12,15,10,4,1,5,8,7,6,2,13,14,0,3,9,11];
  const SL = [11,14,15,12,5,8,7,9,11,13,14,15,6,7,9,8,7,6,8,13,11,9,7,15,7,12,15,9,11,7,13,12,11,13,6,7,14,9,13,15,14,8,13,6,5,12,7,5,11,12,14,15,14,15,9,8,9,14,5,6,8,6,5,12,9,15,5,11,6,8,13,12,5,12,13,14,11,8,5,6];
  const SR = [8,9,9,11,13,15,15,5,7,7,8,11,14,14,12,6,9,13,15,7,12,8,9,11,7,7,12,7,6,15,13,11,9,7,15,11,8,6,6,14,12,13,5,14,13,13,7,5,15,5,8,11,14,14,6,14,6,9,12,9,12,5,15,8,8,5,12,9,12,5,14,6,8,13,6,5,15,13,11,11];

  const msg = new Uint8Array(bytes);
  const bitLen = msg.length * 8;
  const padNeeded = 64 - ((msg.length + 9) % 64);
  const totalLen = msg.length + 1 + (padNeeded === 64 ? 0 : padNeeded) + 8;
  const padded = new Uint8Array(totalLen);
  padded.set(msg);
  padded[msg.length] = 0x80;
  const dv = new DataView(padded.buffer);
  dv.setUint32(totalLen - 8, bitLen >>> 0, true);
  dv.setUint32(totalLen - 4, Math.floor(bitLen / 0x100000000), true);

  let h0 = 0x67452301, h1 = 0xefcdab89, h2 = 0x98badcfe, h3 = 0x10325476, h4 = 0xc3d2e1f0;

  for (let off = 0; off < padded.length; off += 64) {
    const X = [];
    for (let i = 0; i < 16; i++) X[i] = dv.getUint32(off + i * 4, true);

    let al = h0, bl = h1, cl = h2, dl = h3, el = h4;
    let ar = h0, br = h1, cr = h2, dr = h3, er = h4;

    for (let j = 0; j < 80; j++) {
      const r = j >>> 4;
      let t = (al + FL[r](bl, cl, dl) + X[RL[j]] + KL[r]) >>> 0;
      t = (rotl(t, SL[j]) + el) >>> 0;
      al = el; el = dl; dl = rotl(cl, 10); cl = bl; bl = t;

      t = (ar + FR[r](br, cr, dr) + X[RR[j]] + KR[r]) >>> 0;
      t = (rotl(t, SR[j]) + er) >>> 0;
      ar = er; er = dr; dr = rotl(cr, 10); cr = br; br = t;
    }

    const tmp = (h1 + cl + dr) >>> 0;
    h1 = (h2 + dl + er) >>> 0;
    h2 = (h3 + el + ar) >>> 0;
    h3 = (h4 + al + br) >>> 0;
    h4 = (h0 + bl + cr) >>> 0;
    h0 = tmp;
  }

  const out = new Uint8Array(20);
  const ov = new DataView(out.buffer);
  ov.setUint32(0, h0, true); ov.setUint32(4, h1, true); ov.setUint32(8, h2, true);
  ov.setUint32(12, h3, true); ov.setUint32(16, h4, true);
  return out;
}

function base58Encode(bytes) {
  const ALPHABET = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz';
  let num = 0n;
  for (const b of bytes) num = num * 256n + BigInt(b);
  let result = '';
  while (num > 0n) {
    result = ALPHABET[Number(num % 58n)] + result;
    num /= 58n;
  }
  for (const b of bytes) {
    if (b !== 0) break;
    result = '1' + result;
  }
  return result;
}

/* ── Pipeline Helpers ──────────────────────────────────── */
const ARROW_SVG = '<svg viewBox="0 0 24 24" width="20" height="20"><path d="M12 4v12m0 0l-4-4m4 4l4-4" stroke="#f7931a" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>';

function pipelineStage(num, label, hexContent, note, cssClass, sizeStr) {
  return `<div class="stage ${cssClass}">
    <div class="stage-hdr">
      <span class="stage-num">${num}</span>
      <span class="stage-label">${label}</span>
      ${sizeStr ? `<span class="stage-size">${sizeStr}</span>` : ''}
    </div>
    <div class="stage-hex">${hexContent}</div>
    ${note ? `<div class="stage-note">${note}</div>` : ''}
  </div>`;
}

function pipelineArrow() {
  return `<div class="pipe-arrow">${ARROW_SVG}</div>`;
}

function animatePipeline(container) {
  const stages = container.querySelectorAll('.stage');
  const arrows = container.querySelectorAll('.pipe-arrow');
  let delay = 200;
  stages.forEach((s, i) => {
    setTimeout(() => s.classList.add('visible'), delay);
    delay += 220;
    if (arrows[i]) {
      setTimeout(() => arrows[i].classList.add('visible'), delay);
      delay += 100;
    }
  });
}

/* ── Base58Check Address Pipeline ──────────────────────── */
async function computeBase58Check(hashBytes, versionByte) {
  const versioned = new Uint8Array(21);
  versioned[0] = versionByte;
  versioned.set(hashBytes, 1);
  const c1 = await sha256(versioned);
  const c2 = await sha256(c1);
  const checksum = c2.slice(0, 4);
  const payload = new Uint8Array(25);
  payload.set(versioned);
  payload.set(checksum, 21);
  const address = base58Encode(payload);
  return { versioned, c1, c2, checksum, payload, address };
}

/* ── Stack VM Helpers ──────────────────────────────────── */
function stackItemHtml(value, type) {
  const clsMap = { sig:'si-sig', key:'si-key', hash:'si-hash', num:'si-num', bool:'si-bool', dummy:'si-dummy', script:'si-script' };
  const lblMap = { sig:'SIG', key:'KEY', hash:'HASH', num:'', bool:'', dummy:'DUM', script:'REDEEM' };
  const cls = clsMap[type] || 'si-num';
  const lbl = lblMap[type] || '';
  const disp = value.length > 20 ? value.substr(0, 8) + '…' + value.substr(-6) : value || '(empty)';
  return `<div class="stack-item ${cls}"><span class="stack-label">${lbl}</span>${disp}</div>`;
}

function renderStack(stackArray, containerEl, countEl) {
  containerEl.innerHTML = stackArray.length
    ? stackArray.map(s => stackItemHtml(s.v || s.value, s.t || s.type)).join('')
    : '<div class="stack-empty">Empty</div>';
  if (countEl) {
    countEl.textContent = `${stackArray.length} item${stackArray.length !== 1 ? 's' : ''}`;
  }
}

function autoScrollToCurrentStep(scrollContainer) {
  const cur = scrollContainer.querySelector('.script-line.current');
  if (cur) cur.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
}
