import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="ROSY SLOTS", layout="wide")

st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background: #0a0f0a !important;
    margin: 0; padding: 0;
}
[data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stHeader"], footer, header { display: none !important; }
.block-container { padding: 0 !important; max-width: 100% !important; }
</style>
""", unsafe_allow_html=True)

HTML = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Share+Tech+Mono&family=Rajdhani:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
  --bg:     #0a0f0a;
  --gold:   #f5c842;
  --gold2:  #d4940a;
  --red:    #ff2d55;
  --green:  #00ff88;
  --blue:   #00cfff;
  --chrome: #d0d0e0;
  --gray:   #888898;
  --display:'Bebas Neue', cursive;
  --mono:   'Share Tech Mono', monospace;
  --body:   'Rajdhani', sans-serif;
}

body {
  background: var(--bg);
  font-family: var(--body);
  min-height: 100vh;
  overflow-x: hidden;
}

.felt {
  min-height: 100vh;
  background:
    radial-gradient(ellipse at 50% 10%, rgba(0,160,50,0.09) 0%, transparent 55%),
    repeating-linear-gradient(45deg,
      rgba(255,255,255,0.012) 0px, rgba(255,255,255,0.012) 1px,
      transparent 1px, transparent 8px),
    #0a0f0a;
  padding: 0 0 48px;
}

/* ── Marquee ── */
.marquee-wrap {
  overflow: hidden;
  background: #000;
  border-top: 2px solid var(--gold2);
  border-bottom: 2px solid var(--gold2);
  padding: 6px 0;
}
.marquee-track {
  display: inline-flex;
  animation: marquee 22s linear infinite;
  white-space: nowrap;
}
@keyframes marquee { from{transform:translateX(0)} to{transform:translateX(-50%)} }
.marquee-item {
  font-family: var(--mono);
  font-size: 12px;
  color: var(--gold);
  padding: 0 28px;
  border-right: 1px solid #333;
  letter-spacing: 0.06em;
}

/* ── Title ── */
.title-block { text-align: center; padding: 28px 0 12px; }
.title-block h1 {
  font-family: var(--display);
  font-size: clamp(52px, 8vw, 96px);
  letter-spacing: 0.08em;
  line-height: 1;
  background: linear-gradient(180deg, #fff8c0 0%, var(--gold) 35%, var(--gold2) 65%, #a06800 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  filter: drop-shadow(0 0 28px rgba(245,200,66,0.35));
}
.title-block p {
  font-family: var(--mono);
  font-size: 12px;
  color: var(--gray);
  letter-spacing: 0.22em;
  margin-top: 6px;
}

/* ── Stats ── */
.stats-row { display:flex; justify-content:center; gap:40px; margin:0 0 20px; }
.stat { text-align:center; }
.stat-v { font-family:var(--display); font-size:26px; color:var(--gold); letter-spacing:0.05em; }
.stat-l { font-family:var(--mono); font-size:10px; color:var(--gray); letter-spacing:0.15em; }

/* ── Machine ── */
.machine { max-width:1100px; margin:0 auto 24px; padding:0 20px; }
.machine-body {
  background: linear-gradient(180deg, #2e2008 0%, #1a1208 50%, #100c04 100%);
  border: 3px solid var(--gold2);
  border-radius: 22px;
  box-shadow:
    0 0 0 6px #080604,
    0 0 0 8px var(--gold2),
    0 0 60px rgba(245,200,66,0.12),
    inset 0 2px 0 rgba(255,255,255,0.07),
    inset 0 -2px 0 rgba(0,0,0,0.5);
  padding: 22px 22px 28px;
  position: relative;
}
.machine-body::before { content:'✦'; position:absolute; top:12px; left:18px; color:var(--gold2); opacity:.5; font-size:16px; }
.machine-body::after  { content:'✦'; position:absolute; top:12px; right:18px; color:var(--gold2); opacity:.5; font-size:16px; }

.lights { display:flex; justify-content:center; gap:9px; margin-bottom:10px; }
.light  { width:11px; height:11px; border-radius:50%; }
.lr { background:var(--red);   box-shadow:0 0 7px var(--red);   animation:br 0.9s ease-in-out infinite alternate; }
.lg { background:var(--green); box-shadow:0 0 7px var(--green); animation:bg 1.1s ease-in-out infinite alternate; }
.lb { background:var(--blue);  box-shadow:0 0 7px var(--blue);  animation:bb 1.3s ease-in-out infinite alternate; }
.ly { background:var(--gold);  box-shadow:0 0 7px var(--gold);  animation:by 0.7s ease-in-out infinite alternate; }
@keyframes br{0%{opacity:1}100%{opacity:.15}}
@keyframes bg{0%{opacity:.15}100%{opacity:1}}
@keyframes bb{0%{opacity:1}100%{opacity:.2}}
@keyframes by{0%{opacity:.2}100%{opacity:1}}

.machine-sub {
  font-family:var(--display); font-size:20px; letter-spacing:0.3em;
  color:var(--gold); text-align:center;
  text-shadow:0 0 18px rgba(245,200,66,0.4);
  margin-bottom:18px;
}

/* ── Reels housing ── */
.reels-housing {
  background: #000;
  border: 2px solid var(--gold2);
  border-radius: 10px;
  padding: 5px;
  box-shadow: inset 0 0 30px rgba(0,0,0,0.9);
  margin-bottom: 22px;
  position: relative;
}
.reels-housing::after {
  content:''; position:absolute;
  top:50%; left:12px; right:12px; height:1px;
  background:rgba(245,200,66,0.12);
  transform:translateY(-50%);
  pointer-events:none; z-index:10;
}
.reels-row {
  display: grid;
  grid-template-columns: 150px 1fr 1fr 1fr;
  gap: 5px;
}

/* ── Reel ── */
.reel {
  background: linear-gradient(180deg,
    #d8d0b8 0%, #ede8d8 12%, #f8f4ea 40%, #ede8d8 88%, #ccc4a8 100%);
  border-radius: 7px;
  border: 2px solid #a89858;
  height: 160px;
  position: relative;
  overflow: hidden;
  box-shadow:
    inset 0 10px 18px rgba(0,0,0,0.32),
    inset 0 -10px 18px rgba(0,0,0,0.22),
    inset 4px 0 8px rgba(0,0,0,0.1),
    inset -4px 0 8px rgba(0,0,0,0.1);
}
.reel::before {
  content:''; position:absolute; top:0; left:0; right:0; height:44px;
  background:linear-gradient(180deg, rgba(15,8,0,0.72) 0%, transparent 100%);
  z-index:5; pointer-events:none;
}
.reel::after {
  content:''; position:absolute; bottom:0; left:0; right:0; height:44px;
  background:linear-gradient(0deg, rgba(15,8,0,0.72) 0%, transparent 100%);
  z-index:5; pointer-events:none;
}
.reel-label {
  position:absolute; top:5px; left:0; right:0;
  text-align:center; font-family:var(--mono);
  font-size:8px; letter-spacing:0.18em; text-transform:uppercase;
  color:#7a6828; z-index:6;
}

/* Scrolling strip */
.reel-strip {
  position:absolute; left:0; right:0;
  top:0;
  display:flex; flex-direction:column; align-items:center;
}
.strip-cell {
  width:100%; height:160px; flex-shrink:0;
  display:flex; flex-direction:column;
  align-items:center; justify-content:center;
  padding:8px;
}

/* Cell content */
.cell-action-emoji { font-size:36px; line-height:1; margin-bottom:2px; }
.cell-action-text  { font-family:var(--display); font-size:38px; letter-spacing:0.04em; line-height:1; }
.action-buy  { color:#006622; }
.action-sell { color:#880022; }
.action-hold { color:#664400; }

.cell-ticker { font-family:var(--display); font-size:44px; color:#1a1a2e; letter-spacing:0.05em; }
.cell-ticker-sub {
  font-family:var(--mono); font-size:9px; color:#8a7840;
  margin-top:5px; letter-spacing:0.12em;
  border-top:1px solid #c8b870; padding-top:5px;
  width:70%; text-align:center;
}
.cell-formula  { font-family:var(--mono); font-size:11px; color:#1a2a18; text-align:center; line-height:1.5; padding:0 6px; }
.cell-headline { font-family:var(--body); font-size:12px; font-weight:600; color:#1a1a1a; text-align:center; line-height:1.4; padding:0 6px; }

/* ── Spin button ── */
.btn-wrap { text-align:center; }
.spin-btn {
  font-family:var(--display); font-size:28px; letter-spacing:0.18em;
  color:#1a0a00;
  background:linear-gradient(180deg, #f5d060 0%, #d4940a 42%, #a06800 78%, #7a4e00 100%);
  border:none; border-radius:40px;
  padding:13px 64px;
  cursor:pointer;
  box-shadow:0 4px 0 #5a3800, 0 6px 22px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.4);
  transition:transform 0.1s, box-shadow 0.1s;
  user-select:none;
}
.spin-btn:hover:not(:disabled) {
  background:linear-gradient(180deg, #ffe080 0%, #e8a800 42%, #b07000 78%, #885800 100%);
  transform:translateY(-2px);
  box-shadow:0 6px 0 #5a3800, 0 10px 30px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,255,255,0.4);
}
.spin-btn:active:not(:disabled) { transform:translateY(3px); box-shadow:0 1px 0 #5a3800; }
.spin-btn:disabled { opacity:0.6; cursor:not-allowed; }

/* ── Win glow ── */
@keyframes win-glow {
  0%,100% { box-shadow:inset 0 0 30px rgba(0,0,0,0.9); }
  50%      { box-shadow:inset 0 0 10px rgba(0,0,0,0.3), 0 0 60px rgba(245,200,66,0.9), 0 0 120px rgba(245,200,66,0.3); }
}
.housing-win { animation:win-glow 0.35s ease-in-out 5; }

/* ── Result banner ── */
.result-banner { max-width:1100px; margin:0 auto 18px; padding:0 20px; }
.result-inner {
  background:linear-gradient(135deg, #0d1a0a, #111e0d);
  border:1px solid rgba(0,255,136,0.25);
  border-radius:12px;
  padding:18px 28px; text-align:center;
  position:relative; overflow:hidden; display:none;
}
.result-inner.show { display:block; }
.result-inner::before {
  content:''; position:absolute; top:0; left:0; right:0; height:2px;
  background:linear-gradient(90deg, transparent, var(--green), transparent);
}
.result-label { font-family:var(--mono); font-size:10px; letter-spacing:0.22em; color:var(--gray); text-transform:uppercase; margin-bottom:6px; }
.result-action { font-family:var(--display); font-size:38px; letter-spacing:0.1em; margin-bottom:6px; }
.r-buy  { color:var(--green); text-shadow:0 0 20px rgba(0,255,136,0.5); }
.r-sell { color:var(--red);   text-shadow:0 0 20px rgba(255,45,85,0.5); }
.r-hold { color:var(--gold);  text-shadow:0 0 20px rgba(245,200,66,0.5); }
.result-body { font-family:var(--body); font-size:15px; font-weight:500; color:var(--chrome); line-height:1.65; }
.ticker-badge {
  display:inline-block;
  background:rgba(0,207,255,0.12); border:1px solid rgba(0,207,255,0.35);
  color:var(--blue); font-family:var(--mono); font-size:13px;
  padding:2px 10px; border-radius:4px;
}
.result-note { margin-top:10px; font-family:var(--mono); font-size:10px; color:#555; letter-spacing:0.14em; }

/* ── History ── */
.history-wrap { max-width:1100px; margin:0 auto; padding:0 20px; }
.history-panel { background:rgba(0,0,0,0.4); border:1px solid rgba(245,200,66,0.14); border-radius:10px; padding:14px 18px; }
.history-title { font-family:var(--display); font-size:18px; letter-spacing:0.15em; color:var(--gold2); margin-bottom:10px; }
.h-row {
  display:grid; grid-template-columns:90px 72px 1fr 1fr;
  gap:10px; align-items:center;
  padding:6px 0; border-bottom:1px solid rgba(255,255,255,0.05);
}
.h-row:last-child { border-bottom:none; }
.h-action  { font-family:var(--display); font-size:16px; }
.h-ticker  { font-family:var(--mono); color:var(--blue); }
.h-formula { font-family:var(--mono); color:var(--gray); font-size:10px; }
.h-headline{ font-family:var(--body); color:var(--gray); font-size:11px; }

.credit { text-align:center; font-family:var(--mono); font-size:10px; color:#2a2a2a; letter-spacing:0.14em; margin-top:28px; padding:0 20px; }
</style>
</head>
<body>
<div class="felt">

<div class="marquee-wrap" id="marqueeWrap"></div>

<div class="title-block">
  <h1>ROSY SLOTS</h1>
  <p>◆ &nbsp; The World's Most Scientific Investment Advisor &nbsp; ◆</p>
</div>

<div class="stats-row">
  <div class="stat"><div class="stat-v" id="spinCount">0</div><div class="stat-l">Spins</div></div>
  <div class="stat"><div class="stat-v">100%</div><div class="stat-l">Accuracy</div></div>
  <div class="stat"><div class="stat-v">$0</div><div class="stat-l">Liability</div></div>
  <div class="stat"><div class="stat-v">∞</div><div class="stat-l">Confidence</div></div>
</div>

<div class="machine">
  <div class="machine-body">
    <div class="lights" id="lights"></div>
    <div class="machine-sub">◆ &nbsp; WALL STREET ORACLE &nbsp; ◆</div>

    <div class="reels-housing" id="reelsHousing">
      <div class="reels-row">
        <div class="reel" id="reel0">
          <div class="reel-label">Action</div>
          <div class="reel-strip" id="strip0">
            <div class="strip-cell">
              <div class="cell-action-emoji">🎰</div>
              <div class="cell-action-text action-hold">SPIN</div>
            </div>
          </div>
        </div>
        <div class="reel" id="reel1">
          <div class="reel-label">Ticker</div>
          <div class="reel-strip" id="strip1">
            <div class="strip-cell">
              <div class="cell-ticker">???</div>
              <div class="cell-ticker-sub">NYSE / NASDAQ</div>
            </div>
          </div>
        </div>
        <div class="reel" id="reel2">
          <div class="reel-label">Signal</div>
          <div class="reel-strip" id="strip2">
            <div class="strip-cell">
              <div class="cell-formula">Awaiting<br>market signal...</div>
            </div>
          </div>
        </div>
        <div class="reel" id="reel3">
          <div class="reel-label">Catalyst</div>
          <div class="reel-strip" id="strip3">
            <div class="strip-cell">
              <div class="cell-headline">Breaking news<br>loading...</div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="btn-wrap">
      <button class="spin-btn" id="spinBtn" onclick="spin()">🎰 &nbsp; SPIN &nbsp; 🎰</button>
    </div>
  </div>
</div>

<div class="result-banner">
  <div class="result-inner" id="resultBanner">
    <div class="result-label">◆ &nbsp; Oracle Decree &nbsp; ◆</div>
    <div class="result-action" id="resultAction"></div>
    <div class="result-body"  id="resultBody"></div>
    <div class="result-note"  id="resultNote"></div>
  </div>
</div>

<div class="history-wrap">
  <div class="history-panel" id="historyPanel" style="display:none">
    <div class="history-title">◆ Recent Decrees</div>
    <div id="historyRows"></div>
  </div>
</div>

<div class="credit">STONKS SLOTS v2.0 &nbsp;·&nbsp; NOT FINANCIAL ADVICE &nbsp;·&nbsp; ALL LOSSES ARE YOUR OWN &nbsp;·&nbsp; ©2024 WALL STREET ORACLE LLC</div>
</div>

<script>
const ACTIONS = [
  {label:"BUY",  emoji:"🚀", cls:"action-buy",  rcls:"r-buy" },
  {label:"SELL", emoji:"💀", cls:"action-sell", rcls:"r-sell"},
  {label:"HOLD", emoji:"😴", cls:"action-hold", rcls:"r-hold"},
];
const TICKERS = [
  "AAPL","MSFT","NVDA","GOOGL","AMZN","TSLA","META","JPM","V","UNH",
  "XOM","JNJ","WMT","PG","MA","HD","CVX","MRK","ABBV","PEP",
  "KO","AVGO","COST","TMO","MCD","CSCO","ACN","NEE","ABT","DHR",
  "INTC","ADBE","CRM","NFLX","AMD","QCOM","TXN","LIN","HON","PM",
  "UPS","RTX","GE","SBUX","NOW","INTU","CAT","BA","GS","MS",
  "BLK","SPGI","AXP","SYK","ZTS","GILD","COIN","SQ","PLTR","UBER",
  "RIVN","F","GM","NIO","DIS","MRNA","SNAP","RBLX","LYFT","LCID",
];
const FORMULAS = [
  "RSI(14) > 70 → Overbought","MACD crossover bullish 📈",
  "50-DMA > 200-DMA (Golden ✦)","Bollinger Band squeeze",
  "EMA(9) × EMA(21) bullish","Death Cross confirmed ☠",
  "Stochastic %K > %D rising","ADX(14) > 25 → Strong trend",
  "OBV divergence detected","Fibonacci 61.8% retracement",
  "VWAP reclaim breakout","ATR spike → High volatility",
  "Ichimoku cloud breakout ☁","CCI > 100 → Overbought",
  "Williams %R < -80 → Oversold","Parabolic SAR flip bullish",
  "Volume > 2× 20-day average","P/E ratio below sector avg",
  "Beta 1.8 → High momentum","Put/Call ratio 0.4 → Bullish",
  "Short interest > 25% float","IV rank > 80 → Rich premiums",
  "Gamma squeeze imminent 🚀","Cup & Handle breakout",
  "Head & Shoulders breakdown","Triple bottom confirmed",
  "Dark pool prints detected 🐋","Insider buying 3× avg",
  "Elliott Wave 3 in progress","RSI(2) < 10 → Mean revert",
];
const HEADLINES = [
  "Fed signals surprise rate cut amid jobs data slump",
  "NVDA crushes Q2 earnings; raises FY guidance 40%",
  "China manufacturing PMI contracts for 3rd month",
  "Buffett quietly accumulates $4B stake in mystery stock",
  "SEC probes unusual options activity before merger",
  "Tech layoffs hit 50,000 as AI reshapes workforce",
  "Oil surges 8% on surprise OPEC+ production cut",
  "Treasury yields invert sharply; recession fears mount",
  "Retail sales beat forecasts; consumer resilient",
  "Meme stock frenzy returns; GME up 180% premarket",
  "JPMorgan: 'S&P 500 will hit 6,500 by year-end'",
  "Short sellers lose $4.2B in historic squeeze",
  "Crypto markets surge as spot ETF flows hit record",
  "Housing starts collapse to 10-year low on rates",
  "Apple unveils AI-powered device; shares spike 9%",
  "Hedge fund unwinds $12B position; markets wobble",
  "CPI comes in hot at 4.1%; rate cut odds collapse",
  "Elon Musk tweets single word; stock up 35%",
  "Bank of Japan shocks markets with rate hike",
  "Goldman raises gold target to $3,200/oz",
  "Biotech halted; FDA grants breakthrough status",
  "Dollar weakens as DXY breaks key support level",
  "Activist investor takes 9.9% stake; demands spinoff",
  "AI chip shortage to last 'at least 3 years'",
  "Regional bank stocks crater on deposit outflow fears",
  "IPO window reopens; 12 unicorns file S-1 this week",
  "Roaring Kitty posts again; WSB goes haywire 🚀",
  "Fed's Powell signals higher-for-longer path",
  "Mystery whale buys $900M in call options overnight",
  "Earnings season kicks off with record beats across sectors",
];

let spinCount = 0, history = [], isSpinning = false;
function rand(arr){ return arr[Math.floor(Math.random()*arr.length)]; }

function buildMarquee(){
  const sample=[...TICKERS].sort(()=>Math.random()-0.5).slice(0,16);
  const items=sample.map(t=>{
    const px=(Math.random()*800+100).toFixed(2);
    const up=Math.random()>0.42;
    const chg=(Math.random()*3+0.1).toFixed(2);
    return `<span class="marquee-item">${up?'▲':'▼'} ${t} ${px} ${up?'+':'−'}${chg}%</span>`;
  }).join('');
  document.getElementById('marqueeWrap').innerHTML=
    `<div class="marquee-track">${items}${items}</div>`;
}

function buildLights(){
  const cls=['lr','lg','lb','ly'];
  let h='';
  for(let i=0;i<14;i++) h+=`<div class="light ${cls[i%4]}"></div>`;
  document.getElementById('lights').innerHTML=h;
}

function makeActionCell(a){
  return `<div class="strip-cell">
    <div class="cell-action-emoji">${a.emoji}</div>
    <div class="cell-action-text ${a.cls}">${a.label}</div>
  </div>`;
}
function makeTickerCell(t){
  return `<div class="strip-cell">
    <div class="cell-ticker">${t}</div>
    <div class="cell-ticker-sub">NYSE / NASDAQ</div>
  </div>`;
}
function makeFormulaCell(f){
  return `<div class="strip-cell"><div class="cell-formula">${f}</div></div>`;
}
function makeHeadlineCell(h){
  return `<div class="strip-cell"><div class="cell-headline">${h}</div></div>`;
}

function animateReel(stripEl, makeCell, items, finalItem, startDelay, spinDuration, onDone){
  const ROWS = 20;
  const CELL_H = 160;

  // Build strip: random rows + final
  let html = '';
  for(let i=0;i<ROWS;i++) html += makeCell(rand(items));
  html += makeCell(finalItem);
  stripEl.innerHTML = html;
  stripEl.style.transition = 'none';
  stripEl.style.top = '0px';

  // Phase 1: fast random scroll (CSS animation)
  stripEl.style.animation = 'none';

  setTimeout(()=>{
    // Phase 2: ease to final cell
    const targetTop = -(ROWS * CELL_H);
    stripEl.style.transition = `top ${spinDuration*0.5}ms cubic-bezier(0.22,0.8,0.22,1.0)`;
    stripEl.style.top = targetTop + 'px';
    setTimeout(onDone, spinDuration*0.5 + 80);
  }, startDelay + spinDuration*0.5);

  // Fast-scroll illusion: rapidly shift top in first half
  let fastTick = 0;
  const fastInterval = setInterval(()=>{
    fastTick++;
    const offset = (fastTick * CELL_H * 0.6) % (ROWS * CELL_H);
    stripEl.style.transition = 'none';
    stripEl.style.top = -offset + 'px';
  }, 60);
  setTimeout(()=>clearInterval(fastInterval), startDelay + spinDuration*0.5 - 30);
}

function spin(){
  if(isSpinning) return;
  isSpinning = true;
  const btn = document.getElementById('spinBtn');
  btn.disabled = true;
  btn.textContent = '⏳  SPINNING...';

  const action   = rand(ACTIONS);
  const ticker   = rand(TICKERS);
  const formula  = rand(FORMULAS);
  const headline = rand(HEADLINES);

  document.getElementById('resultBanner').classList.remove('show');
  const housing = document.getElementById('reelsHousing');
  housing.classList.remove('housing-win');

  const durations = [800, 1100, 1450, 1850];
  let settled = 0;
  function onDone(){
    settled++;
    if(settled===4){
      housing.classList.add('housing-win');
      showResult(action, ticker, formula, headline);
      btn.disabled = false;
      btn.innerHTML = '🎰 &nbsp; SPIN &nbsp; 🎰';
      isSpinning = false;
      spinCount++;
      document.getElementById('spinCount').textContent = spinCount;
      history.unshift({action, ticker, formula, headline});
      if(history.length>5) history.pop();
      renderHistory();
    }
  }

  animateReel(document.getElementById('strip0'), makeActionCell,  ACTIONS,   action,   0,   durations[0], onDone);
  animateReel(document.getElementById('strip1'), makeTickerCell,  TICKERS,   ticker,   100, durations[1], onDone);
  animateReel(document.getElementById('strip2'), makeFormulaCell, FORMULAS,  formula,  220, durations[2], onDone);
  animateReel(document.getElementById('strip3'), makeHeadlineCell,HEADLINES, headline, 360, durations[3], onDone);
}

function showResult(action, ticker, formula, headline){
  const conf = Math.floor(Math.random()*12)+87;
  const el = document.getElementById('resultBanner');
  document.getElementById('resultAction').className = `result-action ${action.rcls}`;
  document.getElementById('resultAction').innerHTML = `${action.emoji} &nbsp; ${action.label} &nbsp; ${action.emoji}`;
  document.getElementById('resultBody').innerHTML =
    `<span class="ticker-badge">${ticker}</span> &mdash; <em>${formula}</em><br>
     <span style="color:#666;font-size:13px;font-style:italic">"${headline}"</span>`;
  document.getElementById('resultNote').innerHTML =
    `CONFIDENCE: ${conf}% &nbsp;·&nbsp; NOT FINANCIAL ADVICE &nbsp;·&nbsp; SPIN #${spinCount+1}`;
  el.classList.add('show');
}

function renderHistory(){
  if(!history.length) return;
  document.getElementById('historyPanel').style.display='block';
  const clsMap={'BUY':'r-buy','SELL':'r-sell','HOLD':'r-hold'};
  document.getElementById('historyRows').innerHTML = history.map((h,i)=>{
    const op=(1-i*0.15).toFixed(2);
    const short = h.headline.length>58 ? h.headline.slice(0,58)+'…' : h.headline;
    return `<div class="h-row" style="opacity:${op}">
      <span class="h-action ${clsMap[h.action.label]}">${h.action.label}</span>
      <span class="h-ticker">${h.ticker}</span>
      <span class="h-formula">${h.formula}</span>
      <span class="h-headline">${short}</span>
    </div>`;
  }).join('');
}

buildMarquee();
buildLights();
</script>
</body>
</html>
"""

components.html(HTML, height=1120, scrolling=False)
