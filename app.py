import os
import random
from flask import Flask, render_template, request, jsonify, session

app = Flask(__name__)
app.secret_key = os.urandom(24)

MAX_ATTEMPTS = 10

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/new-game', methods=['POST'])
def new_game():
    session['target'] = random.randint(1, 100)
    session['attempts'] = 0
    session['guesses'] = []
    if 'wins' not in session:
        session['wins'] = 0
    if 'streak' not in session:
        session['streak'] = 0
    return jsonify({
        'attempts': 0,
        'guesses': [],
        'wins': session['wins'],
        'streak': session['streak'],
        'message': 'Game started! Guess a number between 1 and 100.'
    })

@app.route('/api/guess', methods=['POST'])
def make_guess():
    if 'target' not in session:
        return jsonify({'error': 'No active game. Start a new game first.'}), 400
    data = request.get_json() or {}
    guess_val = data.get('guess')
    if guess_val is None:
        return jsonify({'error': 'Please enter a guess.'}), 400
    try:
        guess = int(guess_val)
    except (ValueError, TypeError):
        return jsonify({'error': 'Guess must be a number.'}), 400
    if guess < 1 or guess > 100:
        return jsonify({'error': 'Guess must be between 1 and 100.'}), 400
    session['attempts'] = session.get('attempts', 0) + 1
    guesses = session.get('guesses', [])
    guesses.append(guess)
    session['guesses'] = guesses
    target = session['target']
    attempts = session['attempts']
    if guess == target:
        session['wins'] = session.get('wins', 0) + 1
        session['streak'] = session.get('streak', 0) + 1
        session.pop('target')
        return jsonify({
            'correct': True,
            'attempts': attempts,
            'guesses': guesses,
            'wins': session['wins'],
            'streak': session['streak'],
            'message': f'🎉 You got it in {attempts} tries!'
        })
    if attempts >= MAX_ATTEMPTS:
        session['streak'] = 0
        session.pop('target')
        return jsonify({
            'gameOver': True,
            'attempts': attempts,
            'guesses': guesses,
            'wins': session.get('wins', 0),
            'streak': 0,
            'message': f'😢 Out of tries! The number was {target}.'
        })
    hint = '📈 Too low! Go higher.' if guess < target else '📉 Too high! Go lower.'
    return jsonify({
        'correct': False,
        'gameOver': False,
        'attempts': attempts,
        'guesses': guesses,
        'wins': session.get('wins', 0),
        'streak': session.get('streak', 0),
        'message': hint
    })

@app.route('/api/reveal', methods=['POST'])
def reveal_target():
    target = session.get('target')
    if target is None:
        return jsonify({'error': 'No active game.'}), 400
    session.pop('target')
    session['streak'] = 0
    return jsonify({
        'target': target,
        'wins': session.get('wins', 0),
        'streak': 0,
        'message': f'The number was {target}. Better luck next time! 🍀'
    })

if __name__ == '__main__':
    app.run(debug=True)
