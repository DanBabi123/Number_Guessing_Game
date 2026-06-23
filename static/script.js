const msgBox     = document.getElementById('message');
const guessInput = document.getElementById('guess');
const submitBtn  = document.getElementById('submitBtn');
const giveupBtn  = document.getElementById('giveupBtn');
const tries      = document.getElementById('attemptcounter');
const wins       = document.getElementById('scorecounter');
const streak     = document.getElementById('streakcounter');
const history    = document.getElementById('history');

async function generate() {
    const res  = await fetch('/api/new-game', { method: 'POST', headers: { 'Content-Type': 'application/json' } });
    const data = await res.json();
    setMessage('🎮 ' + data.message, '');
    guessInput.value = '';
    guessInput.disabled = false;
    submitBtn.disabled = false;
    giveupBtn.disabled = false;
    tries.textContent   = 0;
    wins.textContent    = data.wins;
    streak.textContent  = data.streak;
    history.innerHTML   = '';
}

async function check() {
    const val = parseInt(guessInput.value, 10);
    if (!guessInput.value || isNaN(val) || val < 1 || val > 100) {
        setMessage('⚠️ Enter a number between 1 and 100.', '');
        return;
    }
    const res  = await fetch('/api/guess', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ guess: val }) });
    const data = await res.json();
    if (!res.ok) { setMessage('⚠️ ' + data.error, ''); return; }
    addHistory(val);
    guessInput.value = '';
    tries.textContent  = data.attempts;
    wins.textContent   = data.wins;
    streak.textContent = data.streak;
    if (data.correct) {
        setMessage(data.message, 'win');
        endGame();
    } else if (data.gameOver) {
        setMessage(data.message, 'lose');
        endGame();
    } else {
        setMessage(data.message, 'hint');
    }
}

async function reveal() {
    const res  = await fetch('/api/reveal', { method: 'POST', headers: { 'Content-Type': 'application/json' } });
    const data = await res.json();
    if (!res.ok) { setMessage('⚠️ ' + data.error, ''); return; }
    wins.textContent   = data.wins;
    streak.textContent = data.streak;
    setMessage(data.message, 'lose');
    endGame();
}

function setMessage(text, type) {
    msgBox.textContent = text;
    msgBox.className   = 'message ' + type;
}

function addHistory(num) {
    const tag = document.createElement('span');
    tag.textContent = num;
    history.appendChild(tag);
}

function endGame() {
    guessInput.disabled = true;
    submitBtn.disabled  = true;
    giveupBtn.disabled  = true;
}

guessInput.addEventListener('keydown', e => { if (e.key === 'Enter' && !submitBtn.disabled) check(); });
