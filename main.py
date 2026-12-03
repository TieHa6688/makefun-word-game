import os

HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wordforge — Anagram Duel</title>
<style>
body{font-family:system-ui,sans-serif;background:#14161f;color:#f2f2f5;margin:0;display:flex;justify-content:center}
main{max-width:560px;width:92%;padding:32px 0 48px}
h1{font-size:28px;margin:0 0 4px}.sub{color:#a7abc0;margin:0 0 20px}
.card{background:#1e2130;border:1px solid #2c3047;border-radius:14px;padding:20px}
.scramble{font-size:40px;letter-spacing:8px;text-align:center;font-weight:700;margin:12px 0}
.row{display:flex;gap:8px;margin-top:12px}
input{flex:1;font-size:18px;padding:10px;border-radius:8px;border:1px solid #3a3f5c;background:#14161f;color:#f2f2f5;text-transform:lowercase}
button{font-size:16px;padding:10px 16px;border-radius:8px;border:0;background:#5b6cff;color:#fff;cursor:pointer}
button.ghost{background:#2c3047}
.stats{display:flex;justify-content:space-between;color:#a7abc0;margin:14px 2px 0}
#msg{min-height:24px;margin-top:10px;font-weight:600}
.good{color:#5fd68b}.bad{color:#ff7b7b}
</style></head><body><main>
<h1>Wordforge</h1>
<p class="sub">Unscramble the hidden word before the clock runs out. Longer words and hot streaks score more; every 5-streak adds 10 seconds.</p>
<div class="card">
<div class="scramble" id="scramble"></div>
<div id="hint" style="text-align:center;color:#a7abc0"></div>
<div class="row"><input id="guess" placeholder="type the word" autocomplete="off"><button id="go">Guess</button></div>
<div class="row"><button class="ghost" id="hintBtn">Hint (-5)</button><button class="ghost" id="skip">Skip</button><button class="ghost" id="restart">Restart</button></div>
<div id="msg"></div>
<div class="stats"><span>Score <b id="score">0</b></span><span>Streak <b id="streak">0</b></span><span>Time <b id="time">60</b>s</span><span>Level <b id="level">1</span></div>
</div></main>
<script>
const WORDS=[["planet","a world that orbits a star"],["garden","where flowers grow"],["bridge","it crosses a river"],["window","you look through it"],["silver","a shiny grey metal"],["jungle","a dense forest"],["rocket","it flies to space"],["puzzle","a game that teases the brain"],["harbor","where ships rest"],["velvet","soft fabric"],["candle","it burns with a flame"],["meadow","a grassy field"],["quartz","a hard crystal"],["banquet","a grand feast"],["voyage","a long journey"],["lantern","a portable light"],["mosaic","art made of small pieces"],["tundra","a frozen plain"],["zephyr","a gentle breeze"],["onyx","a black gemstone"],["cipher","a secret code"],["willow","a tree with drooping branches"],["saffron","a costly golden spice"],["harvest","gathering crops"],["tempest","a violent storm"],["quiver","a case for arrows"],["mirage","an illusion in the desert"],["topaz","a yellow gem"],["scepter","a ruler's staff"],["lagoon","a shallow coastal pool"]];
let score=0,streak=0,time=60,level=1,current=null,timer=null,usedHint=false;
const $=id=>document.getElementById(id);
function scramble(w){let a=w.split("");for(let i=a.length-1;i>0;i--){let j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}let s=a.join("");return s===w?scramble(w):s;}
function next(){current=WORDS[Math.floor(Math.random()*WORDS.length)];usedHint=false;$("scramble").textContent=scramble(current[0]).toUpperCase();$("hint").textContent="";$("guess").value="";$("guess").focus();}
function render(){$("score").textContent=score;$("streak").textContent=streak;$("time").textContent=time;$("level").textContent=level;}
function msg(t,ok){$("msg").textContent=t;$("msg").className=ok?"good":"bad";}
function guess(){const g=$("guess").value.trim().toLowerCase();if(!g)return;
 if(g===current[0]){const pts=current[0].length*10+streak*2-(usedHint?5:0);score+=Math.max(pts,5);streak++;if(streak%5===0){level++;time+=10;msg("Level up! +10 seconds.",true);}else msg("Correct! +"+Math.max(pts,5),true);next();}
 else{streak=0;msg("Not quite — try again.",false);$("guess").select();}
 render();}
function tick(){time--;if(time<=0){clearInterval(timer);msg("Time up! Final score: "+score+". Press Restart to play again.",false);$("guess").disabled=true;}render();}
function start(){score=0;streak=0;time=60;level=1;$("guess").disabled=false;clearInterval(timer);timer=setInterval(tick,1000);msg("",true);next();render();}
$("go").onclick=guess;
$("guess").addEventListener("keydown",e=>{if(e.key==="Enter")guess();});
$("hintBtn").onclick=()=>{usedHint=true;$("hint").textContent="Hint: "+current[1];};
$("skip").onclick=()=>{streak=0;msg("Skipped. It was: "+current[0],false);next();render();};
$("restart").onclick=start;
start();
</script></body></html>
"""

NOTE = """Wordforge — Anagram Duel

Rules: unscramble the hidden word before the 60-second clock runs out.
Controls: type your guess and press Enter or Guess; Hint reveals a clue for -5 points; Skip moves on; Restart starts over.
Scoring: longer words and correct streaks score more; every 5-streak raises the level and adds 10 seconds.
Wordplay: every round is an anagram — the same letters, rearranged — so the fun is spotting the hidden word fast.
Play: open entry.html in any browser. No network or setup needed.
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.html"), "w", encoding="utf-8") as f:
        f.write(HTML)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
