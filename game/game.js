"use strict";

// Wordforge — Anagram Duel.
// Each round scrambles one word from WORDS; the player types the real word.
// Longer words and correct streaks score more; every 5-streak adds 10 seconds.

const WORDS = [
  ["planet", "a world that orbits a star"],
  ["garden", "where flowers grow"],
  ["bridge", "it crosses a river"],
  ["window", "you look through it"],
  ["silver", "a shiny grey metal"],
  ["jungle", "a dense forest"],
  ["rocket", "it flies to space"],
  ["puzzle", "a game that teases the brain"],
  ["harbor", "where ships rest"],
  ["velvet", "soft fabric"],
  ["candle", "it burns with a flame"],
  ["meadow", "a grassy field"],
  ["quartz", "a hard crystal"],
  ["banquet", "a grand feast"],
  ["voyage", "a long journey"],
  ["lantern", "a portable light"],
  ["mosaic", "art made of small pieces"],
  ["tundra", "a frozen plain"],
  ["zephyr", "a gentle breeze"],
  ["onyx", "a black gemstone"],
  ["cipher", "a secret code"],
  ["willow", "a tree with drooping branches"],
  ["saffron", "a costly golden spice"],
  ["harvest", "gathering crops"],
  ["tempest", "a violent storm"],
  ["quiver", "a case for arrows"],
  ["mirage", "an illusion in the desert"],
  ["topaz", "a yellow gem"],
  ["scepter", "a ruler's staff"],
  ["lagoon", "a shallow coastal pool"],
];

const START_SECONDS = 60;
const LEVEL_BONUS_SECONDS = 10;
const STREAK_FOR_LEVEL = 5;
const HINT_COST = 5;

const el = (id) => document.getElementById(id);
const scrambleEl = el("scramble");
const hintEl = el("hint");
const guessEl = el("guess");
const msgEl = el("msg");

let score = 0;
let streak = 0;
let timeLeft = START_SECONDS;
let level = 1;
let roundIndex = 0;
let current = null;
let usedHint = false;
let timer = null;
let playing = false;

// Deterministic scramble: reverse the word, then rotate it, so a round
// always shows the same anagram for the same word.
function scrambleWord(word) {
  const reversed = word.split("").reverse();
  const rotated = reversed.slice(2).concat(reversed.slice(0, 2));
  const result = rotated.join("");
  return result === word ? word.split("").reverse().join("") : result;
}

function render() {
  el("score").textContent = String(score);
  el("streak").textContent = String(streak);
  el("time").textContent = String(timeLeft);
  el("level").textContent = String(level);
}

function showMessage(text, ok) {
  msgEl.textContent = text;
  msgEl.className = ok ? "good" : "bad";
}

function nextRound() {
  current = WORDS[roundIndex % WORDS.length];
  roundIndex += 1;
  usedHint = false;
  scrambleEl.textContent = scrambleWord(current[0]).toUpperCase();
  hintEl.textContent = "";
  guessEl.value = "";
  guessEl.focus();
}

function endGame() {
  playing = false;
  clearInterval(timer);
  guessEl.disabled = true;
  showMessage(
    "Time up! Final score: " + score + " at level " + level + ". Press Restart to play again.",
    false,
  );
  render();
}

function tick() {
  timeLeft -= 1;
  if (timeLeft <= 0) {
    timeLeft = 0;
    endGame();
    return;
  }
  render();
}

function submitGuess() {
  if (!playing) return;
  const guess = guessEl.value.trim().toLowerCase();
  if (!guess) return;
  if (guess === current[0]) {
    const points = Math.max(current[0].length * 10 + streak * 2 - (usedHint ? HINT_COST : 0), 5);
    score += points;
    streak += 1;
    if (streak % STREAK_FOR_LEVEL === 0) {
      level += 1;
      timeLeft += LEVEL_BONUS_SECONDS;
      showMessage("Correct! +" + points + " — level up, +" + LEVEL_BONUS_SECONDS + " seconds.", true);
    } else {
      showMessage("Correct! +" + points, true);
    }
    nextRound();
  } else {
    streak = 0;
    showMessage(
      "Not quite — it is a " + current[0].length + "-letter word using exactly those letters. Try again.",
      false,
    );
    guessEl.select();
  }
  render();
}

function showHint() {
  if (!playing) return;
  usedHint = true;
  hintEl.textContent = "Hint: " + current[1] + " (−" + HINT_COST + " points on this word)";
}

function skipRound() {
  if (!playing) return;
  streak = 0;
  showMessage("Skipped. It was: " + current[0], false);
  nextRound();
  render();
}

function startGame() {
  score = 0;
  streak = 0;
  timeLeft = START_SECONDS;
  level = 1;
  roundIndex = 0;
  playing = true;
  guessEl.disabled = false;
  clearInterval(timer);
  timer = setInterval(tick, 1000);
  showMessage("Unscramble the word. Good luck!", true);
  nextRound();
  render();
}

el("go").addEventListener("click", submitGuess);
guessEl.addEventListener("keydown", (event) => {
  if (event.key === "Enter") submitGuess();
});
el("hintBtn").addEventListener("click", showHint);
el("skip").addEventListener("click", skipRound);
el("restart").addEventListener("click", startGame);

// Screenshot scenes: opening the page with #play or #end shows the game
// mid-duel or finished, exactly as a player would see it.
function applyScene() {
  const scene = window.location.hash;
  if (scene === "#play") {
    startGame();
    score = 145;
    streak = 3;
    timeLeft = 41;
    level = 2;
    roundIndex = 6;
    nextRound();
    showHint();
    showMessage("Correct! +70 — streak bonus growing.", true);
    render();
  } else if (scene === "#end") {
    startGame();
    score = 320;
    streak = 0;
    level = 3;
    roundIndex = 11;
    nextRound();
    timeLeft = 0;
    endGame();
  } else {
    startGame();
  }
}

applyScene();
