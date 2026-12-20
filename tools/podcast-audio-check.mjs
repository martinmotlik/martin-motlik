#!/usr/bin/env node
// Checks a podcast episode before it goes on the site: loudness, peak and, per
// chapter, whether the voice has the same bandwidth and level as the rest.
//
//   node tools/podcast-audio-check.mjs assets/podcast/ep003-….mp3 [assets/podcast/ep003-….chapters.json]
//
// Decodes with macOS afconvert (no ffmpeg needed). Prints integrated loudness
// (ITU-R BS.1770, −70/−10 LU gates), loudness range, sample peak, and for every
// chapter (or every 30 s without a chapters file): level, the "air" above 8 kHz
// relative to the 1–4 kHz voice band, and the frequency where the spectrum ends.
// A chapter whose air is 15 dB or more below the episode's median is marked
// DULL: typically a take generated at a lower sample rate (16 kHz output cuts
// everything above 8 kHz), which sounds muffled next to the other takes.
// Exit code 1 when loudness is outside −16 ± 1 LUFS, the peak is above −1 dBFS
// or any chapter is DULL.
import { execFileSync } from 'node:child_process';
import { readFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [mp3, chaptersFile] = process.argv.slice(2);
if (!mp3) { console.error('usage: node tools/podcast-audio-check.mjs <episode.mp3> [chapters.json]'); process.exit(2); }

const dir = mkdtempSync(join(tmpdir(), 'pod-check-'));
const wav = join(dir, 'a.wav');
execFileSync('afconvert', ['-f', 'WAVE', '-d', 'LEI32@44100', mp3, wav]);
const buf = readFileSync(wav);
rmSync(dir, { recursive: true, force: true });

let off = 12, fs = 44100, ch = 2, data;
while (off < buf.length - 8) {
  const id = buf.toString('ascii', off, off + 4), len = buf.readUInt32LE(off + 4);
  if (id === 'fmt ') { ch = buf.readUInt16LE(off + 10); fs = buf.readUInt32LE(off + 12); }
  if (id === 'data') { data = [off + 8, Math.min(len, buf.length - off - 8)]; break; }
  off += 8 + len + (len & 1);
}
const n = Math.floor(data[1] / 4 / ch);
const chans = Array.from({ length: ch }, () => new Float32Array(n));
for (let i = 0, p = data[0]; i < n; i++) for (let c = 0; c < ch; c++, p += 4) chans[c][i] = buf.readInt32LE(p) / 2147483648;

// ── Loudness (BS.1770) ──────────────────────────────────────────────────────
function biquad(x, b0, b1, b2, a1, a2) {
  const y = new Float64Array(x.length); let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
  for (let i = 0; i < x.length; i++) { const v = b0 * x[i] + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2; x2 = x1; x1 = x[i]; y2 = y1; y1 = v; y[i] = v; }
  return y;
}
function kweight(x) {
  let K = Math.tan(Math.PI * 1681.974450955533 / fs), Q = 0.7071752369554196, Vh = 10 ** (3.999843853973347 / 20), Vb = Vh ** 0.4996667741545416, a0 = 1 + K / Q + K * K;
  const s = biquad(x, (Vh + Vb * K / Q + K * K) / a0, 2 * (K * K - Vh) / a0, (Vh - Vb * K / Q + K * K) / a0, 2 * (K * K - 1) / a0, (1 - K / Q + K * K) / a0);
  K = Math.tan(Math.PI * 38.13547087602444 / fs); Q = 0.5003270373238773; const d = 1 + K / Q + K * K;
  return biquad(s, 1, -2, 1, 2 * (K * K - 1) / d, (1 - K / Q + K * K) / d);
}
const L = (z) => -0.691 + 10 * Math.log10(z);
const kw = chans.map(kweight);
const cum = new Float64Array(n + 1);
for (let i = 0; i < n; i++) { let s = 0; for (const c of kw) s += c[i] * c[i]; cum[i + 1] = cum[i] + s; }
const ms = (a, b) => (cum[b] - cum[a]) / (b - a);
function gated(a, b, block, hop, rel) {
  const zs = []; for (let s = a; s + block <= b; s += hop) zs.push(ms(s, s + block));
  const abs = zs.filter((z) => L(z) > -70); if (!abs.length) return [];
  const gate = L(abs.reduce((x, y) => x + y, 0) / abs.length) + rel;
  return abs.filter((z) => L(z) > gate);
}
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
const integrated = (a, b) => { const g = gated(a, b, Math.round(0.4 * fs), Math.round(0.1 * fs), -10); return g.length ? L(mean(g)) : -Infinity; };
const I = integrated(0, n);
const st = gated(0, n, 3 * fs, fs, -20).map(L).sort((a, b) => a - b);
const LRA = st[Math.floor(0.95 * (st.length - 1))] - st[Math.floor(0.1 * (st.length - 1))];
let peak = 0; for (const c of chans) for (let i = 0; i < n; i++) peak = Math.max(peak, Math.abs(c[i]));

// ── Spectrum per segment ────────────────────────────────────────────────────
const N = 4096, hann = Float64Array.from({ length: N }, (_, i) => 0.5 - 0.5 * Math.cos(2 * Math.PI * i / N));
function fft(re, im) {
  for (let i = 1, j = 0; i < N; i++) { let b = N >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } }
  for (let len = 2; len <= N; len <<= 1) {
    const ang = -2 * Math.PI / len, wr = Math.cos(ang), wi = Math.sin(ang), h = len / 2;
    for (let i = 0; i < N; i += len) {
      let cr = 1, ci = 0;
      for (let k = 0; k < h; k++) {
        const a = i + k, b = a + h, vr = re[b] * cr - im[b] * ci, vi = re[b] * ci + im[b] * cr;
        re[b] = re[a] - vr; im[b] = im[a] - vi; re[a] += vr; im[a] += vi;
        const t = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t;
      }
    }
  }
}
const bin = (f) => Math.round(f * N / fs);
function spectrum(t0, t1) {
  const pow = new Float64Array(N / 2); let frames = 0;
  for (let s = Math.floor(t0 * fs); s + N <= Math.min(n, Math.floor(t1 * fs)); s += N) {
    const re = new Float64Array(N), im = new Float64Array(N); let e = 0;
    for (let i = 0; i < N; i++) { let v = 0; for (const c of chans) v += c[s + i]; v /= ch; e += v * v; re[i] = v * hann[i]; }
    if (10 * Math.log10(e / N + 1e-20) < -40) continue;           // speech only
    fft(re, im); frames++;
    for (let k = 0; k < N / 2; k++) pow[k] += re[k] * re[k] + im[k] * im[k];
  }
  const band = (a, b) => { let s = 0; for (let k = bin(a); k < bin(b); k++) s += pow[k]; return s / (bin(b) - bin(a)); };
  const voice = band(1000, 4000);
  const air = 10 * Math.log10(band(8500, 12000) / voice);
  // where the spectrum ends: the highest 250 Hz band still within 50 dB of the voice band
  let top = 0;
  for (let f = 250; f + 250 <= Math.min(20000, fs / 2); f += 250) if (10 * Math.log10(band(f, f + 250) / voice) > -50) top = f + 250;
  return { frames, air, top };
}

const clock = (t) => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}`;
const dur = n / fs;
let segs;
if (chaptersFile) {
  const chs = JSON.parse(readFileSync(chaptersFile, 'utf8')).chapters;
  segs = chs.map((c, i) => ({ title: c.title, t0: c.startTime, t1: chs[i + 1]?.startTime ?? dur }));
} else {
  segs = []; for (let t = 0; t < dur; t += 30) segs.push({ title: '', t0: t, t1: Math.min(dur, t + 30) });
}
for (const s of segs) {
  Object.assign(s, spectrum(s.t0, s.t1));
  s.lufs = integrated(Math.floor(s.t0 * fs), Math.floor(s.t1 * fs));
}
const airs = segs.filter((s) => s.frames).map((s) => s.air).sort((a, b) => a - b);
const median = airs[Math.floor(airs.length / 2)];

const problems = [];
console.log(`${mp3}\n  ${clock(dur)} (${dur.toFixed(1)} s), ${ch} ch, ${fs} Hz`);
console.log(`  loudness ${I.toFixed(1)} LUFS · range ${LRA.toFixed(1)} LU · sample peak ${(20 * Math.log10(peak)).toFixed(1)} dBFS`);
if (Math.abs(I + 16) > 1) problems.push(`loudness ${I.toFixed(1)} LUFS, target −16 ± 1`);
if (20 * Math.log10(peak) > -1) problems.push('peak above −1 dBFS');
console.log('\n  start  level      air   ends at   chapter');
for (const s of segs) {
  const dull = s.frames && s.air <= median - 15;
  const loud = Number.isFinite(s.lufs) && Math.abs(s.lufs - I) > 2;
  if (dull) problems.push(`${clock(s.t0)} ${s.title || ''}: muffled, the sound ends at ${(s.top / 1000).toFixed(1)} kHz`);
  if (loud) problems.push(`${clock(s.t0)} ${s.title || ''}: ${(s.lufs - I).toFixed(1)} LU from the episode`);
  console.log(`  ${clock(s.t0).padStart(5)}  ${s.lufs.toFixed(1).padStart(5)} LUFS  ${s.air.toFixed(0).padStart(4)} dB  ${(s.top / 1000).toFixed(1).padStart(5)} kHz  ${s.title}${dull ? '   ← DULL' : ''}${loud ? '   ← LEVEL' : ''}`);
}
console.log(`\n  air = energy at 8.5–12 kHz relative to the 1–4 kHz voice band (median ${median.toFixed(0)} dB)`);
if (problems.length) { console.log('\nProblems:\n  ' + problems.join('\n  ')); process.exit(1); }
console.log('\nOK');
