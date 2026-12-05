// ElevenLabs voiceover with word timestamps.
// Usage: node backend/scripts/voiceover.mjs <script.txt> <out-dir> [voiceId | earn | noir] [--preset earn|noir] [--model id]
//        [--speed 1.0] [--stability 0.52] [--similarity 0.78] [--style 0.18] [--chain intimate|noir|none] [--verify 1|0]
// Writes <out-dir>/vo.mp3 and <out-dir>/words.json ([{w, s, e}] in seconds). Default voice: Liam (content reels).
//
// --preset noir (dark-story-reel): deep documentary narrator, tension settings (stability 0.38, similarity 0.80,
//   style 0.35, speed 0.93, eleven_multilingual_v2) and the cinema-VO chain: highpass 65 Hz, +3 dB warmth @110 Hz,
//   +2 dB presence @3.5 kHz, 3:1 compression. The untreated take is kept as <out-dir>/vo-raw.mp3.
// --preset earn (dark-story-reel, EarnEdits look, 22 Nov 2026): calm, intimate, close-mic conversational narrator,
//   stability 0.52, similarity 0.78, style 0.18, speed 1.0, eleven_multilingual_v2, gentle "intimate" chain, and a
//   MANDATORY speech-to-text check (ElevenLabs scribe_v1): the transcript is aligned to the script and any word the
//   model invented or dropped (e.g. a "Freeza"-style glitch) fails the run with exit code 2. Report: <out-dir>/asr.json.
// Legacy env vars VO_MODEL / VO_SPEED / VO_STABILITY still work.
import { readFileSync, writeFileSync, mkdirSync, renameSync } from "node:fs";
import { join } from "node:path";
import { execFileSync } from "node:child_process";
import { need, FFMPEG } from "./_env.mjs";

const NOIR_VOICE = "jumP4YgL6qcL2qz3jaSF"; // Christopher, deep calm narrator (owner's pick, 22 Nov 2026; legacy noir look)
const EARN_VOICE = "eocOcfJL8piTXLNNpSCR"; // Jonathan, warm calm narrator: permanent channel voice (owner's pick, 22 Nov 2026)
const PRESETS = {
  earn: { voice: EARN_VOICE, model: "eleven_multilingual_v2", stability: 0.52, similarity: 0.78, style: 0.18, speed: 1.0, chain: "intimate", verify: true },
  noir: { voice: NOIR_VOICE, model: "eleven_multilingual_v2", stability: 0.38, similarity: 0.8, style: 0.35, speed: 0.93, chain: "noir" },
};
const CHAINS = {
  intimate: "highpass=f=70,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.5:g=-1,equalizer=f=10000:t=q:w=1:g=1,acompressor=threshold=-22dB:ratio=2:attack=12:release=180:makeup=1.5",
  noir: "highpass=f=65,equalizer=f=110:t=q:w=1.1:g=3,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=140:makeup=2",
};

const argv = process.argv.slice(2);
const pos = [], flags = {};
for (let i = 0; i < argv.length; i++) { if (argv[i].startsWith("--")) flags[argv[i].slice(2)] = argv[++i]; else pos.push(argv[i]); }
const [txt, outDir, voiceArg] = pos;
if (!txt || !outDir) { console.log("node backend/scripts/voiceover.mjs <script.txt> <out-dir> [voiceId|earn|noir] [--preset earn|noir] [--model id] [--speed n] [--stability n] [--similarity n] [--style n] [--chain intimate|noir|none] [--verify 1|0]"); process.exit(1); }

const preset = PRESETS[flags.preset || (PRESETS[voiceArg] ? voiceArg : "")] || {};
const voice = (voiceArg && !PRESETS[voiceArg]) ? voiceArg : (preset.voice || (flags.preset || PRESETS[voiceArg] ? "" : "TX3LPaxmHKxFdv7VOQHJ"));
if (!voice) { console.error("This preset has no voice yet. Pass a voice id as the third argument (or set EARN_VOICE)."); process.exit(1); }
const model = flags.model || process.env.VO_MODEL || preset.model || "eleven_v3";
const num = (k, env) => flags[k] != null ? +flags[k] : (process.env[env] != null ? +process.env[env] : preset[k]);
const settings = Object.fromEntries(Object.entries({
  stability: num("stability", "VO_STABILITY"), similarity_boost: num("similarity", "VO_SIMILARITY"),
  style: num("style", "VO_STYLE"), speed: num("speed", "VO_SPEED"),
}).filter(([, v]) => v != null && !Number.isNaN(v)));
const chain = flags.chain || preset.chain || "none";

const key = need("ELEVENLABS_API_KEY");
const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voice}/with-timestamps?output_format=mp3_44100_128`, {
  method: "POST", headers: { "xi-api-key": key, "Content-Type": "application/json" },
  body: JSON.stringify({ text: readFileSync(txt, "utf8"), model_id: model, ...(Object.keys(settings).length ? { voice_settings: settings } : {}) }),
});
if (!res.ok) { console.error(`ElevenLabs error ${res.status}: ${await res.text()}`); process.exit(1); }
const j = await res.json();
mkdirSync(outDir, { recursive: true });
const out = join(outDir, "vo.mp3");
writeFileSync(out, Buffer.from(j.audio_base64, "base64"));
const a = j.alignment, words = []; let cur = null;
a.characters.forEach((ch, i) => {
  if (/\s/.test(ch)) { if (cur) words.push(cur); cur = null; return; }
  if (!cur) cur = { w: "", s: a.character_start_times_seconds[i], e: 0 };
  cur.w += ch; cur.e = a.character_end_times_seconds[i];
});
if (cur) words.push(cur);
writeFileSync(join(outDir, "words.json"), JSON.stringify(words, null, 1));

if (chain !== "none" && CHAINS[chain]) {
  const raw = join(outDir, "vo-raw.mp3");
  renameSync(out, raw);
  execFileSync(FFMPEG, ["-y", "-v", "error", "-i", raw, "-af", CHAINS[chain], "-ar", "44100", "-b:a", "192k", out]);
}
const verify = flags.verify != null ? flags.verify !== "0" : !!preset.verify;
let verdict = "";
if (verify) {
  // Speech-to-text the final take and align it to the script, word by word.
  const fd = new FormData();
  fd.append("model_id", "scribe_v1");
  fd.append("file", new Blob([readFileSync(out)], { type: "audio/mpeg" }), "vo.mp3");
  const sr = await fetch("https://api.elevenlabs.io/v1/speech-to-text", { method: "POST", headers: { "xi-api-key": key }, body: fd });
  if (!sr.ok) { console.error(`ASR check failed to run (${sr.status}): ${await sr.text()}`); process.exit(2); }
  const heard = (await sr.json()).text || "";
  const norm = (t) => t.toLowerCase().replace(/\[[^\]]*\]/g, " ").replace(/[-–—]/g, " ").replace(/[^a-z0-9' ]/g, " ").replace(/'/g, "").split(/\s+/).filter(Boolean);
  const A = norm(readFileSync(txt, "utf8")), B = norm(heard);
  // LCS alignment
  const L = Array.from({ length: A.length + 1 }, () => new Int32Array(B.length + 1));
  for (let i = A.length - 1; i >= 0; i--) for (let k = B.length - 1; k >= 0; k--) L[i][k] = A[i] === B[k] ? L[i + 1][k + 1] + 1 : Math.max(L[i + 1][k], L[i][k + 1]);
  const missing = [], extra = []; let i = 0, k = 0;
  while (i < A.length && k < B.length) { if (A[i] === B[k]) { i++; k++; } else if (L[i + 1][k] >= L[i][k + 1]) missing.push(A[i++]); else extra.push(B[k++]); }
  while (i < A.length) missing.push(A[i++]); while (k < B.length) extra.push(B[k++]);
  // Numbers: the script spells them out, the ASR may print digits. Those differences are reported, not failed.
  const NUM = /^(\d+|zero|oh|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion|and|a|m|percent|dollars?|st|nd|rd|th|first|second|third|eighth|am|pm)$/;
  const badMissing = missing.filter((w) => !NUM.test(w)), badExtra = extra.filter((w) => !NUM.test(w));
  const pass = !badMissing.length && !badExtra.length;
  writeFileSync(join(outDir, "asr.json"), JSON.stringify({ pass, heard, missing, extra, badMissing, badExtra }, null, 1));
  verdict = pass ? " · ASR PASS" : ` · ASR FAIL (invented: ${badExtra.join(", ") || "none"}; dropped: ${badMissing.join(", ") || "none"})`;
  if (!pass) { console.error(`ASR check FAILED. Heard: "${heard}". See ${join(outDir, "asr.json")}. Regenerate this take.`); process.exitCode = 2; }
}
console.log(`Wrote vo.mp3 and words.json (${words.length} words) to ${outDir} · voice ${voice} · ${model} · ${JSON.stringify(settings)} · chain ${chain}${verdict}`);
