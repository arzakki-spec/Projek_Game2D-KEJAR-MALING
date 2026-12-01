/**
 * ==============================================================================
 * GAME: MALING KOMPLEK (KABUR DARI HANSIP)
 *
 * Fitur Lengkap:
 * - Pre-Game Lobby (Markas Maling): Pilih & Unlock 4 Karakter, Upgrade 4 Fitur
 *   (Sepatu Kencang, Karung Ajaib, Magnet Jarahan, Perisai Anti-Hansip),
 *   serta Pengaturan Kecepatan Awal, Lokasi Start, & Audio.
 * - Brankas Saldo Jarahan persisten via localStorage.
 * - Transisi 3 Background bertema (Komplek, Gang Madura, Kota) tiap 300m.
 * - Kecepatan bertahap mulai 450m.
 * - Peluit Hansip di awal & akhir, kontrol Lompat, Slide, & Fast-Fall.
 * ==============================================================================
 */

// ==============================================================================
// 1. SOUND SYNTHESIZER (WEB AUDIO API - 100% OFFLINE & INSTANT)
// ==============================================================================
class SoundManager {
  constructor() {
    this.ctx = null;
    this.isMuted = false;
  }

  init() {
    if (!this.ctx) {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (AudioCtx) {
        this.ctx = new AudioCtx();
      }
    }
    if (this.ctx && this.ctx.state === "suspended") {
      this.ctx.resume();
    }
  }

  playJump() {
    this.init();
    if (!this.ctx || this.isMuted) return;

    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = "sine";
    const now = this.ctx.currentTime;
    osc.frequency.setValueAtTime(220, now);
    osc.frequency.exponentialRampToValueAtTime(560, now + 0.15);

    gain.gain.setValueAtTime(0.28, now);
    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.18);

    osc.connect(gain);
    gain.connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + 0.18);
  }

  playFastFall() {
    this.init();
    if (!this.ctx || this.isMuted) return;

    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = "sine";
    const now = this.ctx.currentTime;
    osc.frequency.setValueAtTime(480, now);
    osc.frequency.exponentialRampToValueAtTime(130, now + 0.12);

    gain.gain.setValueAtTime(0.24, now);
    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.13);

    osc.connect(gain);
    gain.connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + 0.13);
  }

  playSlide() {
    this.init();
    if (!this.ctx || this.isMuted) return;

    const bufferSize = this.ctx.sampleRate * 0.12;
    const buffer = this.ctx.createBuffer(1, bufferSize, this.ctx.sampleRate);
    const data = buffer.getChannelData(0);
    for (let i = 0; i < bufferSize; i++) {
      data[i] = Math.random() * 2 - 1;
    }

    const noise = this.ctx.createBufferSource();
    noise.buffer = buffer;

    const filter = this.ctx.createBiquadFilter();
    filter.type = "lowpass";
    filter.frequency.setValueAtTime(800, this.ctx.currentTime);

    const gain = this.ctx.createGain();
    const now = this.ctx.currentTime;
    gain.gain.setValueAtTime(0.18, now);
    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.12);

    noise.connect(filter);
    filter.connect(gain);
    gain.connect(this.ctx.destination);
    noise.start(now);
  }

  playLoot() {
    this.init();
    if (!this.ctx || this.isMuted) return;

    const now = this.ctx.currentTime;
    const notes = [659.25, 987.77]; // E5, B5
    notes.forEach((freq, idx) => {
      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.type = "triangle";
      osc.frequency.setValueAtTime(freq, now + idx * 0.06);
      gain.gain.setValueAtTime(0.25, now + idx * 0.06);
      gain.gain.exponentialRampToValueAtTime(0.01, now + idx * 0.06 + 0.18);
      osc.connect(gain);
      gain.connect(this.ctx.destination);
      osc.start(now + idx * 0.06);
      osc.stop(now + idx * 0.06 + 0.18);
    });
  }

  playUnlock() {
    this.init();
    if (!this.ctx || this.isMuted) return;

    const now = this.ctx.currentTime;
    const notes = [523.25, 659.25, 783.99, 1046.5, 1318.5];
    notes.forEach((freq, idx) => {
      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.type = "triangle";
      osc.frequency.setValueAtTime(freq, now + idx * 0.06);
      gain.gain.setValueAtTime(0.26, now + idx * 0.06);
      gain.gain.exponentialRampToValueAtTime(0.01, now + idx * 0.06 + 0.22);
      osc.connect(gain);
      gain.connect(this.ctx.destination);
      osc.start(now + idx * 0.06);
      osc.stop(now + idx * 0.06 + 0.22);
    });
  }

  playShieldBreak() {
    this.init();
    if (!this.ctx || this.isMuted) return;

    const now = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = "sawtooth";
    osc.frequency.setValueAtTime(880, now);
    osc.frequency.exponentialRampToValueAtTime(180, now + 0.25);

    gain.gain.setValueAtTime(0.32, now);
    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.26);

    osc.connect(gain);
    gain.connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + 0.26);
  }

  playLevelUp() {
    this.init();
    if (!this.ctx || this.isMuted) return;

    const now = this.ctx.currentTime;
    const notes = [523.25, 659.25, 783.99, 1046.5];
    notes.forEach((freq, idx) => {
      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.type = "sine";
      osc.frequency.setValueAtTime(freq, now + idx * 0.08);
      gain.gain.setValueAtTime(0.2, now + idx * 0.08);
      gain.gain.exponentialRampToValueAtTime(0.01, now + idx * 0.08 + 0.22);
      osc.connect(gain);
      gain.connect(this.ctx.destination);
      osc.start(now + idx * 0.08);
      osc.stop(now + idx * 0.08 + 0.22);
    });
  }

  _playWhistleBlast(startTime, duration, baseFreq = 2750, volume = 0.22) {
    const osc = this.ctx.createOscillator();
    const lfo = this.ctx.createOscillator();
    const lfoGain = this.ctx.createGain();
    const gain = this.ctx.createGain();

    osc.type = "triangle";
    osc.frequency.setValueAtTime(baseFreq, startTime);

    lfo.type = "sine";
    lfo.frequency.setValueAtTime(38, startTime);
    lfoGain.gain.setValueAtTime(160, startTime);

    lfo.connect(lfoGain);
    lfoGain.connect(osc.frequency);

    gain.gain.setValueAtTime(0.01, startTime);
    gain.gain.linearRampToValueAtTime(volume, startTime + 0.02);
    gain.gain.setValueAtTime(volume, startTime + Math.max(0.02, duration - 0.04));
    gain.gain.exponentialRampToValueAtTime(0.001, startTime + duration);

    osc.connect(gain);
    gain.connect(this.ctx.destination);

    lfo.start(startTime);
    osc.start(startTime);
    lfo.stop(startTime + duration);
    osc.stop(startTime + duration);
  }

  playHansipStart() {
    this.init();
    if (!this.ctx || this.isMuted || this.ctx.state !== "running") return false;

    const now = this.ctx.currentTime;
    this._playWhistleBlast(now, 0.14, 2700, 0.2);
    this._playWhistleBlast(now + 0.2, 0.34, 2850, 0.24);
    return true;
  }

  playBusted() {
    this.init();
    if (!this.ctx || this.isMuted) return;

    const now = this.ctx.currentTime;

    const thud = this.ctx.createOscillator();
    const thudGain = this.ctx.createGain();
    thud.type = "sawtooth";
    thud.frequency.setValueAtTime(150, now);
    thud.frequency.exponentialRampToValueAtTime(32, now + 0.28);
    thudGain.gain.setValueAtTime(0.5, now);
    thudGain.gain.exponentialRampToValueAtTime(0.01, now + 0.28);
    thud.connect(thudGain);
    thudGain.connect(this.ctx.destination);
    thud.start(now);
    thud.stop(now + 0.28);

    this._playWhistleBlast(now + 0.12, 0.14, 2750, 0.24);
    this._playWhistleBlast(now + 0.32, 0.14, 2800, 0.24);
    this._playWhistleBlast(now + 0.52, 0.42, 2900, 0.26);

    const alarm = this.ctx.createOscillator();
    const alarmGain = this.ctx.createGain();
    alarm.type = "sawtooth";
    alarm.frequency.setValueAtTime(420, now + 0.35);
    alarm.frequency.linearRampToValueAtTime(320, now + 0.75);
    alarmGain.gain.setValueAtTime(0.12, now + 0.35);
    alarmGain.gain.exponentialRampToValueAtTime(0.001, now + 0.8);
    alarm.connect(alarmGain);
    alarmGain.connect(this.ctx.destination);
    alarm.start(now + 0.35);
    alarm.stop(now + 0.8);
  }
}

const sounds = new SoundManager();

// ==============================================================================
// 2. DATA KARAKTER, UPGRADE, & PENYIMPANAN (PERSISTENCE)
// ==============================================================================
const SAVE_KEY = "maling_komplek_save_v1";

const CHARACTERS = [
  {
    id: "classic",
    name: "Bang Jago",
    title: "Maling Komplek Klasik",
    folder: "images/thief",
    price: 0,
    perkText: "Seimbang & Lincah",
    desc: "Kaos belang, kupluk hitam, & karung goni Rp siap aksi!",
    jumpMult: 1.0,
    lootMult: 1.0,
    magnetBonus: 0,
    startShieldBonus: 0,
  },
  {
    id: "ninja",
    name: "Mbah Ninja",
    title: "Ninja Atap Malam",
    folder: "images/chars/ninja",
    price: 1500000,
    perkText: "Lompatan +8% Lebih Tinggi",
    desc: "Ahli parkour genteng komplek dengan gulungan emas.",
    jumpMult: 1.08,
    lootMult: 1.05,
    magnetBonus: 0,
    startShieldBonus: 0,
  },
  {
    id: "cyber",
    name: "Om Cyber",
    title: "Hacker Neon 2077",
    folder: "images/chars/cyber",
    price: 3500000,
    perkText: "Magnet +80px & Jarahan +15%",
    desc: "Dilengkapi visor pemindai uang & ransel server canggih.",
    jumpMult: 1.0,
    lootMult: 1.15,
    magnetBonus: 80,
    startShieldBonus: 0,
  },
  {
    id: "sultan",
    name: "Sultan Gabut",
    title: "Maling Tuxedo Berdasi",
    folder: "images/chars/sultan",
    price: 6000000,
    perkText: "+1 Perisai Gratis & Jarahan +35%",
    desc: "Mencuri dengan gaya elegan membawa koper emas berkilau.",
    jumpMult: 1.0,
    lootMult: 1.35,
    magnetBonus: 30,
    startShieldBonus: 1,
  },
];

const UPGRADE_DEFS = [
  {
    id: "speed",
    icon: "👟",
    name: "Sepatu Kencang",
    desc: "Tambah kecepatan lari dasar (+15 px/s per level) & jarak tempuh lebih cepat.",
    maxLevel: 5,
    costs: [400000, 900000, 1600000, 2600000, 4000000],
  },
  {
    id: "lootMult",
    icon: "💰",
    name: "Karung Ajaib",
    desc: "Nilai uang setiap barang jarahan meningkat +20% per level!",
    maxLevel: 5,
    costs: [500000, 1100000, 2000000, 3200000, 5000000],
  },
  {
    id: "magnet",
    icon: "🧲",
    name: "Magnet Jarahan",
    desc: "Menarik uang, gas melon, & emas otomatis dari jarak jauh (+50px/lvl).",
    maxLevel: 5,
    costs: [600000, 1200000, 2200000, 3500000, 5500000],
  },
  {
    id: "shield",
    icon: "🛡️",
    name: "Perisai Anti-Hansip",
    desc: "Mulai aksi dengan perisai yang menahan tabrakan (+1 perisai/level).",
    maxLevel: 3,
    costs: [1000000, 2500000, 5000000],
  },
];

const SPEED_MODES = {
  normal: { baseSpeed: 250, lootMult: 1.0 },
  fast: { baseSpeed: 310, lootMult: 1.25 },
  extreme: { baseSpeed: 375, lootMult: 1.5 },
};

function loadSaveData() {
  // Bersihkan sisa localStorage lama agar tidak terbawa antar sesi tutup-buka web
  localStorage.removeItem(SAVE_KEY);
  localStorage.removeItem("maling_high_score");

  const defaults = {
    bankBalance: 0,
    highScore: 0,
    unlockedChars: ["classic"],
    selectedChar: "classic",
    upgrades: { speed: 0, lootMult: 0, magnet: 0, shield: 0 },
    settings: { speedMode: "normal", startBg: 0, audioEnabled: true },
  };

  try {
    // Gunakan sessionStorage: progress tersimpan selama web masih dibuka,
    // dan otomatis di-reset total setelah tab/browser web game ditutup!
    const raw = sessionStorage.getItem(SAVE_KEY);
    if (!raw) return defaults;
    const parsed = JSON.parse(raw);
    return {
      bankBalance: parsed.bankBalance ?? 0,
      highScore: parsed.highScore ?? 0,
      unlockedChars: Array.isArray(parsed.unlockedChars) ? parsed.unlockedChars : ["classic"],
      selectedChar: parsed.selectedChar || "classic",
      upgrades: { ...defaults.upgrades, ...(parsed.upgrades || {}) },
      settings: { ...defaults.settings, ...(parsed.settings || {}) },
    };
  } catch {
    return defaults;
  }
}

let saveData = loadSaveData();

function persistSaveData() {
  sessionStorage.setItem(SAVE_KEY, JSON.stringify(saveData));
}

function resetAllProgress() {
  sessionStorage.removeItem(SAVE_KEY);
  localStorage.removeItem(SAVE_KEY);
  localStorage.removeItem("maling_high_score");
  saveData = loadSaveData();
  sounds.isMuted = !saveData.settings.audioEnabled;
  renderLobby();
  sounds.playSlide();
}

function getActiveChar() {
  return CHARACTERS.find((c) => c.id === saveData.selectedChar) || CHARACTERS[0];
}

// ==============================================================================
// 3. ELEMEN DOM & VARIABEL GAMEPLAY
// ==============================================================================
const board = document.getElementById("board");
const bgLayer1 = document.getElementById("bg-layer-1");
const bgLayer2 = document.getElementById("bg-layer-2");
const area = document.getElementById("area");
const thief = document.getElementById("thief");
const hansip = document.getElementById("hansip");
const scoreEl = document.getElementById("score");
const lootValEl = document.getElementById("loot_val");
const highScoreEl = document.getElementById("high_score");
const shieldHudEl = document.getElementById("shield-hud");
const shieldCountEl = document.getElementById("shield_count");

const lobbyOverlayEl = document.getElementById("lobby-overlay");
const bankBalanceEl = document.getElementById("bank_balance");
const charGridEl = document.getElementById("char-grid");
const upgradeGridEl = document.getElementById("upgrade-grid");

const gameOverEl = document.getElementById("game-over");
const finalScoreEl = document.getElementById("final_score");
const finalLootEl = document.getElementById("final_loot");
const finalBankEl = document.getElementById("final_bank");
const finalHighEl = document.getElementById("final_high");

const BACKGROUNDS = [
  { name: "Komplek Perumahan", url: "images/background/bg_komplek.svg" },
  { name: "Gang & Warung Madura", url: "images/background/bg_gang.svg" },
  { name: "Jalan Raya Perkotaan", url: "images/background/bg_kota.svg" },
];
let currentBgIndex = 0;
let isCrossfading = false;
let crossfadeTimeout = null;

// Konstanta Fisika
const GROUND_Y = 75;
const THIEF_X = 170;
const GRAVITY = 1500;
const BASE_JUMP_FORCE = 700;

// Status Permainan
let isInLobby = true;
let isPlaying = false;
let isGameOver = false;
let lastTime = 0;
let bgPositionX = 0;
let distanceTraveled = 0;
let score = 0;
let lootTotal = 0;
let currentTier = 0;
let currentSpeed = 250;

// Satpam / Hansip
let hansipX = 15;
let isHansipVisible = true;
let hansipStartSoundPlayed = false;

// Fisika & Power-Up Pemain
let thiefY = 0;
let thiefVelocityY = 0;
let isJumping = false;
let isSliding = false;
let currentRunFrame = 1;
let activeShields = 0;
let invincibleTimer = 0;

// Koleksi Objek Aktif
let obstacles = [];
let loots = [];
let distanceSinceLastObstacle = 0;
let nextObstacleGap = 500;

// Sinkronkan audio setting awal
sounds.isMuted = !saveData.settings.audioEnabled;
highScoreEl.innerText = saveData.highScore.toLocaleString("id-ID");

function tryPlayHansipStartSound() {
  if (!hansipStartSoundPlayed && isHansipVisible && !isGameOver && isPlaying) {
    if (sounds.playHansipStart()) {
      hansipStartSoundPlayed = true;
    }
  }
}

// ==============================================================================
// 4. MARKAS MALING (LOBBY, KARAKTER, UPGRADE, PENGATURAN)
// ==============================================================================
function renderLobby() {
  bankBalanceEl.innerText = saveData.bankBalance.toLocaleString("id-ID");
  highScoreEl.innerText = saveData.highScore.toLocaleString("id-ID");
  renderCharGrid();
  renderUpgradeGrid();
  renderSettingsState();
  applyCharacterVisual("run1");
  applyBackgroundImmediate(saveData.settings.startBg);
}

function switchTab(tabId, btnEl) {
  document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
  document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
  btnEl.classList.add("active");
  document.getElementById(`tab-${tabId}`).classList.add("active");
}

function renderCharGrid() {
  charGridEl.innerHTML = "";
  CHARACTERS.forEach((char) => {
    const isUnlocked = saveData.unlockedChars.includes(char.id);
    const isEquipped = saveData.selectedChar === char.id;
    const canAfford = saveData.bankBalance >= char.price;

    const card = document.createElement("div");
    card.className = `shop-card ${isEquipped ? "equipped" : ""} ${!isUnlocked ? "locked" : ""}`;

    let btnHtml = "";
    if (isEquipped) {
      btnHtml = `<button class="shop-btn btn-equipped" disabled>✓ SEDANG DIPAKAI</button>`;
    } else if (isUnlocked) {
      btnHtml = `<button class="shop-btn btn-select" onclick="selectCharacter('${char.id}')">PILIH KARAKTER</button>`;
    } else {
      const lockIcon = canAfford ? "🔓" : "🔒";
      btnHtml = `<button class="shop-btn btn-buy ${canAfford ? "" : "disabled"}" onclick="buyCharacter('${char.id}', this)">${lockIcon} BUKA: Rp ${char.price.toLocaleString("id-ID")}</button>`;
    }

    card.innerHTML = `
      <div class="shop-thumb">
        <img src="${char.folder}/run1.svg" alt="${char.name}">
        ${!isUnlocked ? '<span class="lock-badge">🔒</span>' : ""}
      </div>
      <div class="shop-body">
        <div class="shop-title">${char.name}</div>
        <div class="shop-perk">★ ${char.perkText}</div>
        <div class="shop-desc">${char.desc}</div>
        ${btnHtml}
      </div>
    `;
    charGridEl.appendChild(card);
  });
}

function selectCharacter(charId) {
  if (!saveData.unlockedChars.includes(charId)) return;
  saveData.selectedChar = charId;
  persistSaveData();
  sounds.playLoot();
  renderCharGrid();
  applyCharacterVisual("run1");
}

function buyCharacter(charId, btnEl) {
  const char = CHARACTERS.find((c) => c.id === charId);
  if (!char || saveData.unlockedChars.includes(charId)) return;

  if (saveData.bankBalance < char.price) {
    const card = btnEl.closest(".shop-card");
    card.classList.remove("shake");
    void card.offsetWidth;
    card.classList.add("shake");
    return;
  }

  saveData.bankBalance -= char.price;
  saveData.unlockedChars.push(charId);
  saveData.selectedChar = charId;
  persistSaveData();
  sounds.playUnlock();
  renderLobby();
}

function renderUpgradeGrid() {
  upgradeGridEl.innerHTML = "";
  UPGRADE_DEFS.forEach((upg) => {
    const curLevel = saveData.upgrades[upg.id] || 0;
    const isMax = curLevel >= upg.maxLevel;
    const nextCost = isMax ? 0 : upg.costs[curLevel];
    const canAfford = saveData.bankBalance >= nextCost;

    let pipsHtml = `<div class="level-pips">`;
    for (let i = 0; i < upg.maxLevel; i++) {
      pipsHtml += `<div class="pip ${i < curLevel ? "filled" : ""}"></div>`;
    }
    pipsHtml += `</div>`;

    let btnHtml = "";
    if (isMax) {
      btnHtml = `<button class="shop-btn btn-max" disabled>★ LEVEL MAKSIMAL</button>`;
    } else {
      const lockIcon = canAfford ? "⬆️" : "🔒";
      btnHtml = `<button class="shop-btn btn-buy ${canAfford ? "" : "disabled"}" onclick="buyUpgrade('${upg.id}', this)">${lockIcon} UPGRADE (LVL ${curLevel + 1}): Rp ${nextCost.toLocaleString("id-ID")}</button>`;
    }

    const card = document.createElement("div");
    card.className = `shop-card ${curLevel === 0 && !canAfford ? "locked" : ""}`;
    card.innerHTML = `
      <div class="shop-thumb">${upg.icon}</div>
      <div class="shop-body">
        <div class="shop-title">${upg.name} <small style="color:#facc15;">(${curLevel}/${upg.maxLevel})</small></div>
        ${pipsHtml}
        <div class="shop-desc">${upg.desc}</div>
        ${btnHtml}
      </div>
    `;
    upgradeGridEl.appendChild(card);
  });
}

function buyUpgrade(upgId, btnEl) {
  const upg = UPGRADE_DEFS.find((u) => u.id === upgId);
  if (!upg) return;

  const curLevel = saveData.upgrades[upgId] || 0;
  if (curLevel >= upg.maxLevel) return;

  const cost = upg.costs[curLevel];
  if (saveData.bankBalance < cost) {
    const card = btnEl.closest(".shop-card");
    card.classList.remove("shake");
    void card.offsetWidth;
    card.classList.add("shake");
    return;
  }

  saveData.bankBalance -= cost;
  saveData.upgrades[upgId] = curLevel + 1;
  persistSaveData();
  sounds.playUnlock();
  renderLobby();
}

function renderSettingsState() {
  document.querySelectorAll("#speed-mode-group .seg-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.val === saveData.settings.speedMode);
  });
  document.querySelectorAll("#start-bg-group .seg-btn").forEach((btn) => {
    btn.classList.toggle("active", Number(btn.dataset.val) === saveData.settings.startBg);
  });
  document.querySelectorAll("#audio-group .seg-btn").forEach((btn) => {
    const wantOn = btn.dataset.val === "on";
    btn.classList.toggle("active", wantOn === saveData.settings.audioEnabled);
  });
}

function setSpeedMode(mode) {
  saveData.settings.speedMode = mode;
  persistSaveData();
  renderSettingsState();
}

function setStartBg(bgIdx) {
  saveData.settings.startBg = bgIdx;
  persistSaveData();
  renderSettingsState();
  applyBackgroundImmediate(bgIdx);
}

function setAudioEnabled(enabled) {
  saveData.settings.audioEnabled = enabled;
  sounds.isMuted = !enabled;
  persistSaveData();
  renderSettingsState();
  if (enabled) sounds.playLoot();
}

function applyBackgroundImmediate(bgIdx) {
  clearTimeout(crossfadeTimeout);
  currentBgIndex = bgIdx % BACKGROUNDS.length;
  isCrossfading = false;
  bgLayer1.style.backgroundImage = `url('${BACKGROUNDS[currentBgIndex].url}')`;
  bgLayer2.style.opacity = "0";
}

function applyCharacterVisual(pose) {
  const char = getActiveChar();
  thief.style.backgroundImage = `url('${char.folder}/${pose}.svg')`;
}

function startGameFromLobby() {
  sounds.init();
  lobbyOverlayEl.style.display = "none";
  isInLobby = false;
  retryGame();
}

function openLobbyFromGameOver() {
  gameOverEl.style.display = "none";
  isGameOver = false;
  isPlaying = false;
  isInLobby = true;

  obstacles.forEach((o) => o.el.remove());
  loots.forEach((l) => l.el.remove());
  obstacles = [];
  loots = [];

  thief.className = "";
  thief.style.bottom = `${GROUND_Y}px`;
  hansip.style.transition = "none";
  hansip.style.left = "15px";
  hansip.style.display = "block";
  shieldHudEl.style.display = "none";

  renderLobby();
  lobbyOverlayEl.style.display = "flex";
}

// ==============================================================================
// 5. INPUT HANDLING (KEYBOARD & TOUCH/CLICK)
// ==============================================================================
const keysPressed = {};

window.addEventListener("keydown", (e) => {
  sounds.init();

  if (isInLobby) {
    if (e.code === "Space" || e.code === "Enter") {
      e.preventDefault();
      startGameFromLobby();
    }
    return;
  }

  if (isGameOver && (e.code === "Space" || e.code === "Enter")) {
    e.preventDefault();
    retryGame();
    return;
  }

  if (!isPlaying || isGameOver) return;

  tryPlayHansipStartSound();

  if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") {
    e.preventDefault();
    triggerJump();
  }

  if (e.code === "ArrowDown" || e.code === "KeyS") {
    e.preventDefault();
    if (isJumping) {
      triggerFastFall();
    } else if (!isSliding) {
      triggerSlide(true);
    }
  }

  keysPressed[e.code] = true;
});

window.addEventListener("keyup", (e) => {
  keysPressed[e.code] = false;
  if (e.code === "ArrowDown" || e.code === "KeyS") {
    triggerSlide(false);
  }
});

board.addEventListener("pointerdown", (e) => {
  sounds.init();
  if (isInLobby || isGameOver || !isPlaying) return;

  tryPlayHansipStartSound();

  if (e.clientY > window.innerHeight * 0.7) {
    if (isJumping) {
      triggerFastFall();
    } else {
      triggerSlide(true);
    }
  } else {
    triggerJump();
  }
});

board.addEventListener("pointerup", () => {
  triggerSlide(false);
});

function triggerJump() {
  if (thiefY === 0 && !isSliding) {
    const activeChar = getActiveChar();
    isJumping = true;
    thiefVelocityY = BASE_JUMP_FORCE * activeChar.jumpMult;
    sounds.playJump();
    thief.classList.add("jumping");
    applyCharacterVisual("jump");
  }
}

function triggerFastFall() {
  if (isJumping && thiefVelocityY > -750) {
    thiefVelocityY = -750;
    sounds.playFastFall();
  }
}

function triggerSlide(active) {
  if (active) {
    if (thiefY === 0 && !isSliding) {
      isSliding = true;
      thief.classList.add("sliding");
      applyCharacterVisual("slide");
      sounds.playSlide();
    }
  } else {
    if (isSliding) {
      isSliding = false;
      thief.classList.remove("sliding");
      if (!isJumping && !isGameOver) {
        applyCharacterVisual(`run${currentRunFrame}`);
      }
    }
  }
}

// ==============================================================================
// 6. GENERATOR OBSTACLE, LOOT, & TRANSISI BACKGROUND
// ==============================================================================
const OBSTACLE_TYPES = [
  { type: "trash", className: "obs-trash", w: 85, h: 85, bottom: GROUND_Y, needJump: true },
  { type: "dog", className: "obs-dog", w: 100, h: 90, bottom: GROUND_Y, needJump: true },
  { type: "pot", className: "obs-pot", w: 76, h: 84, bottom: GROUND_Y, needJump: true },
  { type: "clothesline", className: "obs-clothesline", w: 155, h: 95, bottom: GROUND_Y + 60, needSlide: true },
  { type: "cable", className: "obs-cable", w: 145, h: 88, bottom: GROUND_Y + 65, needSlide: true },
];

const LOOT_TYPES = [
  { type: "money", className: "loot-money", value: 100000 },
  { type: "gas", className: "loot-gas", value: 250000 },
  { type: "gold", className: "loot-gold", value: 500000 },
];

function spawnObstacle() {
  const isOverhead = Math.random() < 0.4;
  const pool = isOverhead
    ? OBSTACLE_TYPES.filter((o) => o.needSlide)
    : OBSTACLE_TYPES.filter((o) => o.needJump);

  const template = pool[Math.floor(Math.random() * pool.length)];
  const el = document.createElement("div");
  el.className = `obstacle ${template.className}`;

  const startX = window.innerWidth + 100;
  el.style.left = `${startX}px`;
  el.style.bottom = `${template.bottom}px`;
  area.appendChild(el);

  obstacles.push({
    el,
    template,
    x: startX,
    y: template.bottom,
    w: template.w,
    h: template.h,
  });

  if (Math.random() < 0.75) {
    if (template.needJump) {
      spawnLoot(startX - 50, GROUND_Y + 25);
      spawnLoot(startX + template.w / 2 - 20, GROUND_Y + 145);
      spawnLoot(startX + template.w + 15, GROUND_Y + 25);
    } else {
      spawnLoot(startX + 15, GROUND_Y + 10);
      spawnLoot(startX + template.w - 25, GROUND_Y + 10);
    }
  }
}

function spawnLoot(x, y) {
  const rand = Math.random();
  let lootTemplate = LOOT_TYPES[0];
  if (rand > 0.9) lootTemplate = LOOT_TYPES[2];
  else if (rand > 0.65) lootTemplate = LOOT_TYPES[1];

  const el = document.createElement("div");
  el.className = `loot-item ${lootTemplate.className}`;
  el.style.left = `${x}px`;
  el.style.bottom = `${y}px`;
  area.appendChild(el);

  loots.push({
    el,
    template: lootTemplate,
    x,
    y,
    w: 48,
    h: 48,
  });
}

function showLootPopup(x, y, text, color = "#facc15") {
  const popup = document.createElement("div");
  popup.className = "loot-popup";
  popup.style.color = color;
  popup.innerText = text;
  popup.style.left = `${x}px`;
  popup.style.bottom = `${y + 20}px`;
  area.appendChild(popup);
  setTimeout(() => popup.remove(), 700);
}

function showSpeedAlert(level) {
  sounds.playLevelUp();
  const banner = document.createElement("div");
  banner.className = "speed-banner";
  banner.innerHTML = `⚡ LEVEL ${level}: KECEPATAN BERTAMBAH! 🏃`;
  board.appendChild(banner);
  setTimeout(() => banner.remove(), 1600);
}

function checkBackgroundTransition() {
  const startBg = saveData.settings.startBg || 0;
  const targetIndex = (startBg + Math.floor(score / 300)) % BACKGROUNDS.length;
  if (targetIndex !== currentBgIndex && !isCrossfading) {
    triggerBackgroundCrossfade(targetIndex);
  }
}

function triggerBackgroundCrossfade(targetIndex) {
  isCrossfading = true;
  currentBgIndex = targetIndex;
  const target = BACKGROUNDS[targetIndex];

  bgLayer2.style.backgroundImage = `url('${target.url}')`;
  bgLayer2.style.opacity = "1";

  clearTimeout(crossfadeTimeout);
  crossfadeTimeout = setTimeout(() => {
    bgLayer1.style.backgroundImage = `url('${target.url}')`;
    bgLayer2.style.opacity = "0";
    isCrossfading = false;
  }, 1800);
}

function updateShieldHUD() {
  if (activeShields > 0) {
    shieldHudEl.style.display = "block";
    shieldCountEl.innerText = activeShields;
    thief.classList.add("shielded");
  } else {
    shieldHudEl.style.display = "none";
    thief.classList.remove("shielded");
  }
}

// ==============================================================================
// 7. DETEKSI TABRAKAN & MAGNET JARAHAN
// ==============================================================================
function checkCollisions() {
  const thiefW = isSliding ? 100 : 72;
  const thiefH = isSliding ? 42 : 88;
  const thiefLeft = THIEF_X + 18;
  const thiefRight = thiefLeft + thiefW;
  const thiefBottom = GROUND_Y + thiefY + 4;
  const thiefTop = thiefBottom + thiefH;

  // 1. Cek Tabrakan dengan Rintangan (kecuali sedang invincible)
  if (invincibleTimer <= 0) {
    for (let i = obstacles.length - 1; i >= 0; i--) {
      const obs = obstacles[i];
      const paddingX = 22;
      const paddingY = 14;
      const obsLeft = obs.x + paddingX;
      const obsRight = obs.x + obs.w - paddingX;
      const obsBottom = obs.y + paddingY;
      const obsTop = obs.y + obs.h - paddingY;

      const overlapX = thiefRight > obsLeft && thiefLeft < obsRight;
      const overlapY = thiefTop > obsBottom && thiefBottom < obsTop;

      if (overlapX && overlapY) {
        if (activeShields > 0) {
          // Perisai menahan tabrakan!
          activeShields -= 1;
          updateShieldHUD();
          sounds.playShieldBreak();
          showLootPopup(THIEF_X + 20, GROUND_Y + thiefY + 90, "🛡️ PERISAI PECAH!", "#22d3ee");

          obs.el.remove();
          obstacles.splice(i, 1);

          invincibleTimer = 1.6;
          thief.classList.add("invincible");
          return;
        } else {
          triggerGameOver();
          return;
        }
      }
    }
  }

  // 2. Cek Pengambilan Barang Jarahan (Loot) + Bonus Multiplier
  const activeChar = getActiveChar();
  const speedConf = SPEED_MODES[saveData.settings.speedMode] || SPEED_MODES.normal;
  const lootMultiplier =
    activeChar.lootMult * (1 + (saveData.upgrades.lootMult || 0) * 0.2) * speedConf.lootMult;

  for (let i = loots.length - 1; i >= 0; i--) {
    const loot = loots[i];
    const lootLeft = loot.x;
    const lootRight = loot.x + loot.w;
    const lootBottom = loot.y;
    const lootTop = loot.y + loot.h;

    const overlapX = thiefRight > lootLeft && thiefLeft < lootRight;
    const overlapY = thiefTop > lootBottom && thiefBottom < lootTop;

    if (overlapX && overlapY) {
      const gained = Math.round(loot.template.value * lootMultiplier);
      lootTotal += gained;
      lootValEl.innerText = lootTotal.toLocaleString("id-ID");
      sounds.playLoot();
      showLootPopup(loot.x, loot.y, `+Rp ${gained.toLocaleString("id-ID")}`);

      loot.el.remove();
      loots.splice(i, 1);
    }
  }
}

// ==============================================================================
// 8. MAIN GAME LOOP (REQUEST ANIMATION FRAME - 60/144 FPS SMOOTH)
// ==============================================================================
function gameLoop(timestamp) {
  if (!isPlaying || isGameOver || isInLobby) return;

  if (!lastTime) lastTime = timestamp;
  const dt = Math.min((timestamp - lastTime) / 1000, 0.05);
  lastTime = timestamp;

  // Hitung Kecepatan Awal + Upgrade Sepatu + Peningkatan Bertahap Tiap 450m
  const speedConf = SPEED_MODES[saveData.settings.speedMode] || SPEED_MODES.normal;
  const startSpeed = speedConf.baseSpeed + (saveData.upgrades.speed || 0) * 15;

  const newTier = Math.floor(score / 450);
  if (newTier > currentTier) {
    currentTier = newTier;
    showSpeedAlert(currentTier + 1);
  }
  currentSpeed = startSpeed + Math.min(currentTier * 40, 240);

  // Jarak Tempuh
  distanceTraveled += currentSpeed * dt;
  score = Math.floor(distanceTraveled / 12);
  scoreEl.innerText = score.toLocaleString("id-ID");

  // Update Timer Kebal Setelah Perisai Pecah
  if (invincibleTimer > 0) {
    invincibleTimer -= dt;
    if (invincibleTimer <= 0) {
      invincibleTimer = 0;
      thief.classList.remove("invincible");
    }
  }

  // Satpam Ditinggal Lari
  if (isHansipVisible) {
    hansipX -= 65 * dt;
    hansip.style.left = `${hansipX}px`;
    if (hansipX <= -180) {
      isHansipVisible = false;
      hansip.style.display = "none";
    }
  }

  // Parallax Scrolling Sinkron pada Kedua Layer Background
  bgPositionX -= currentSpeed * 0.45 * dt;
  if (bgPositionX <= -1920) bgPositionX += 1920;
  bgLayer1.style.backgroundPosition = `${bgPositionX}px 0px`;
  bgLayer2.style.backgroundPosition = `${bgPositionX}px 0px`;
  checkBackgroundTransition();

  // Fisika Maling
  if (isJumping) {
    thiefY += thiefVelocityY * dt;
    thiefVelocityY -= GRAVITY * dt;

    if (thiefY <= 0) {
      thiefY = 0;
      thiefVelocityY = 0;
      isJumping = false;
      thief.classList.remove("jumping");

      if (keysPressed["ArrowDown"] || keysPressed["KeyS"]) {
        triggerSlide(true);
      } else {
        applyCharacterVisual(`run${currentRunFrame}`);
      }
    }
    thief.style.bottom = `${GROUND_Y + thiefY}px`;
  } else {
    thief.style.bottom = `${GROUND_Y}px`;
  }

  // Animasi Lari Sesuai Karakter Aktif
  if (!isJumping && !isSliding) {
    const frameIndex = Math.floor((distanceTraveled / 38) % 4) + 1;
    if (frameIndex !== currentRunFrame) {
      currentRunFrame = frameIndex;
      applyCharacterVisual(`run${currentRunFrame}`);
    }
  }

  // Spawn & Pergerakan Rintangan
  distanceSinceLastObstacle += currentSpeed * dt;
  if (distanceSinceLastObstacle >= nextObstacleGap) {
    spawnObstacle();
    distanceSinceLastObstacle = 0;
    nextObstacleGap = 480 + Math.random() * 320;
  }

  for (let i = obstacles.length - 1; i >= 0; i--) {
    const obs = obstacles[i];
    obs.x -= currentSpeed * dt;
    obs.el.style.left = `${obs.x}px`;
    if (obs.x < -150) {
      obs.el.remove();
      obstacles.splice(i, 1);
    }
  }

  // Pergerakan Barang Jarahan + Efek Magnet Otomatis
  const activeChar = getActiveChar();
  const magnetRadius = (saveData.upgrades.magnet || 0) * 50 + activeChar.magnetBonus;
  const thiefCenterX = THIEF_X + 55;
  const thiefCenterY = GROUND_Y + thiefY + 45;

  for (let i = loots.length - 1; i >= 0; i--) {
    const loot = loots[i];
    loot.x -= currentSpeed * dt;

    if (magnetRadius > 0) {
      const dx = thiefCenterX - (loot.x + loot.w / 2);
      const dy = thiefCenterY - (loot.y + loot.h / 2);
      const dist = Math.hypot(dx, dy);
      if (dist < magnetRadius && dist > 1) {
        const pullSpeed = 560;
        loot.x += (dx / dist) * pullSpeed * dt;
        loot.y += (dy / dist) * pullSpeed * dt;
        loot.el.style.bottom = `${loot.y}px`;
      }
    }

    loot.el.style.left = `${loot.x}px`;
    if (loot.x < -100) {
      loot.el.remove();
      loots.splice(i, 1);
    }
  }

  checkCollisions();

  if (isPlaying && !isGameOver && !isInLobby) {
    requestAnimationFrame(gameLoop);
  }
}

// ==============================================================================
// 9. GAME OVER & RETRY
// ==============================================================================
function triggerGameOver() {
  isGameOver = true;
  isPlaying = false;

  sounds.playBusted();

  thief.classList.remove("jumping", "sliding", "shielded", "invincible");
  thief.classList.add("caught");
  applyCharacterVisual("caught");

  hansip.style.display = "block";
  hansip.style.transition = "none";
  hansip.style.left = "-140px";
  void hansip.offsetWidth;
  hansip.style.transition = "left 0.65s cubic-bezier(0.2, 0.9, 0.3, 1)";
  hansip.style.left = "75px";

  // Masukkan hasil jarahan ke Saldo Brankas & cek Rekor Tertinggi
  saveData.bankBalance += lootTotal;
  if (score > saveData.highScore) {
    saveData.highScore = score;
  }
  persistSaveData();

  highScoreEl.innerText = saveData.highScore.toLocaleString("id-ID");
  finalScoreEl.innerText = score.toLocaleString("id-ID");
  finalLootEl.innerText = lootTotal.toLocaleString("id-ID");
  finalBankEl.innerText = saveData.bankBalance.toLocaleString("id-ID");
  finalHighEl.innerText = saveData.highScore.toLocaleString("id-ID");

  setTimeout(() => {
    gameOverEl.style.display = "block";
  }, 350);
}

function retryGame() {
  gameOverEl.style.display = "none";
  lobbyOverlayEl.style.display = "none";

  obstacles.forEach((o) => o.el.remove());
  loots.forEach((l) => l.el.remove());
  obstacles = [];
  loots = [];

  isInLobby = false;
  isGameOver = false;
  isPlaying = true;
  lastTime = 0;
  distanceTraveled = 0;
  score = 0;
  lootTotal = 0;
  currentTier = 0;

  const speedConf = SPEED_MODES[saveData.settings.speedMode] || SPEED_MODES.normal;
  currentSpeed = speedConf.baseSpeed + (saveData.upgrades.speed || 0) * 15;

  thiefY = 0;
  thiefVelocityY = 0;
  isJumping = false;
  isSliding = false;
  currentRunFrame = 1;
  invincibleTimer = 0;
  distanceSinceLastObstacle = 0;
  nextObstacleGap = 500;

  // Hitung Perisai Awal (Upgrade + Bonus Karakter)
  const activeChar = getActiveChar();
  activeShields = (saveData.upgrades.shield || 0) + activeChar.startShieldBonus;
  updateShieldHUD();

  scoreEl.innerText = "0";
  lootValEl.innerText = "0";
  thief.className = "";
  if (activeShields > 0) thief.classList.add("shielded");
  thief.style.bottom = `${GROUND_Y}px`;
  applyCharacterVisual("run1");

  // Reset Satpam di belakang maling
  hansip.style.transition = "none";
  hansipX = 15;
  hansip.style.left = "15px";
  hansip.style.display = "block";
  isHansipVisible = true;
  hansipStartSoundPlayed = false;
  tryPlayHansipStartSound();

  // Terapkan Background Awal sesuai Setting
  applyBackgroundImmediate(saveData.settings.startBg || 0);

  requestAnimationFrame(gameLoop);
}

// ==============================================================================
// 10. INISIALISASI HALAMAN: BUKA MARKAS PERSIAPAN DULU
// ==============================================================================
window.addEventListener("load", () => {
  isInLobby = true;
  isPlaying = false;
  renderLobby();
});
