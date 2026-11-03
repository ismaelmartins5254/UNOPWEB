import os

from flask import Flask, render_template_string

app = Flask(__name__)


@app.get("/")
def index():
    return render_template_string(PAGE)


PAGE = r'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>UNO de Mesa</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    :root{font-family:'Space Grotesk',sans-serif;color:#f5f1e8;background:#111713;--green:#a8e44f;--red:#f05a49;--yellow:#f3c94e;--blue:#4e9de8;--line:#354039}
    *{box-sizing:border-box}body{margin:0;min-height:100vh;background:radial-gradient(ellipse at 50% 30%,#223427 0,#111713 65%)}
    button,input{font:inherit}button{cursor:pointer}button:disabled{cursor:not-allowed;opacity:.5}
    header{height:72px;padding:0 5vw;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #ffffff12}
    .brand{display:flex;gap:12px;align-items:center;font-size:19px;font-weight:700}.brand-mark{width:34px;height:34px;border-radius:50%;background:var(--red);display:grid;place-items:center;color:#fff;font-size:13px;transform:rotate(-12deg);box-shadow:4px 0 var(--yellow),-4px 0 var(--blue)}
    .local-tag{font:12px 'DM Mono',monospace;color:#aab5ac}.local-tag:before{content:'';display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--green);margin-right:8px}
    main{max-width:1080px;margin:0 auto;padding:52px 24px 70px}.eyebrow{font:12px 'DM Mono',monospace;color:var(--green);text-transform:uppercase;letter-spacing:1px}.intro h1{font-size:clamp(38px,7vw,72px);line-height:.98;margin:13px 0 12px}.intro p{color:#aab5ac;margin:0 0 28px;font-size:16px}.hidden{display:none!important}
    .mode-choice{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;max-width:680px}.mode-option{min-height:108px;text-align:left;border:1px solid var(--line);border-radius:5px;padding:17px;background:#18211b;color:#f5f1e8;transition:border-color .15s,background .15s}.mode-option:hover,.mode-option.selected{border-color:var(--green);background:#202d22}.mode-option strong{display:block;font-size:17px;margin-bottom:5px}.mode-option span{color:#aab5ac;font-size:13px;line-height:1.4}.mode-option.selected strong{color:var(--green)}
    .setup-fields{max-width:680px;margin-top:18px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.setup-fields label{font-size:12px;color:#aab5ac;display:grid;gap:7px}.setup-fields input{width:100%;padding:13px 14px;border:1px solid var(--line);border-radius:4px;background:#18211b;color:#fff;outline:none}.setup-fields input:focus{border-color:var(--green)}.setup-actions{margin-top:16px}.action{border:0;border-radius:5px;padding:13px 17px;font-weight:700}.primary{background:var(--green);color:#15200f}.secondary{background:#26332a;color:#f5f1e8}.notice{min-height:22px;color:var(--yellow);font-size:14px;margin-top:12px}
    .game{margin-top:18px}.game-top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:18px}.mode-label{font:12px 'DM Mono',monospace;color:#bdc8be}.players{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px}.player{border:1px solid var(--line);background:#19221c;padding:9px 12px;border-radius:4px;font-size:13px;color:#bbc5bd}.player.active{border-color:var(--green);color:var(--green)}.player b{font:12px 'DM Mono',monospace;margin-left:6px;color:#f3eee1}
    .table{min-height:250px;border:1px solid #405448;border-radius:8px;background:linear-gradient(135deg,#203b2c,#17291e);display:flex;align-items:center;justify-content:center;gap:34px;position:relative;overflow:hidden}.table:before{content:'';position:absolute;inset:12px;border:1px solid #ffffff12;border-radius:50%}.pile{position:relative;z-index:1;text-align:center}.pile-label{font:11px 'DM Mono',monospace;color:#b8c5bb;margin-bottom:8px;text-transform:uppercase}.card{width:70px;height:102px;border:3px solid #f7f2e7;border-radius:9px;background:#faf6eb;color:#172019;display:grid;place-items:center;font-weight:700;font-size:20px;box-shadow:0 5px 12px #0005;position:relative;transform:rotate(-5deg);flex:0 0 70px}.card:after{content:'';position:absolute;inset:4px;border:1px solid currentColor;border-radius:6px;opacity:.22;pointer-events:none}.card.red{background:#ef5c4d;color:#fff}.card.yellow{background:#f1ce4e;color:#25251d}.card.green{background:#65bd63;color:#fff}.card.blue{background:#4a91d4;color:#fff}.card.wild{background:conic-gradient(#4a91d4 0 25%,#ef5c4d 0 50%,#f1ce4e 0 75%,#65bd63 0);color:white;text-shadow:0 1px 3px #000}.top-card{margin:auto;cursor:default}.deck-card{transform:rotate(5deg);background:repeating-linear-gradient(45deg,#e94c42 0 7px,#cf3c37 7px 14px);color:white}.current-color{font:11px 'DM Mono',monospace;color:#d4ded5;margin-top:13px}.turn-message{position:absolute;bottom:15px;z-index:1;color:#e3eadf;font-size:14px;text-align:center;padding:0 16px}.controls{display:flex;justify-content:center;gap:10px;margin:16px 0}.hand-area{margin-top:26px}.hand-heading{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.hand-heading h2{font-size:17px;margin:0}.hand-heading span{color:#abb8ad;font:12px 'DM Mono',monospace}.hand{display:flex;gap:9px;overflow-x:auto;padding:5px 4px 16px;min-height:135px}.hand .card{transition:transform .15s,filter .15s}.hand .card.playable:hover{transform:translateY(-9px) rotate(0);filter:brightness(1.08)}.hand .card.unplayable{filter:grayscale(.7);opacity:.57}.pass-screen,.result-screen{border:1px solid var(--line);background:#18211b;padding:25px 20px;text-align:center;border-radius:5px}.pass-screen h2,.result-screen h2{font-size:22px;margin:0 0 8px}.pass-screen p,.result-screen p{color:#aab5ac;margin:0 0 18px}.color-picker{display:flex;justify-content:center;gap:11px;margin:14px}.color-picker button{width:44px;height:44px;border-radius:50%;border:2px solid #fff8}.color-picker button:hover{outline:2px solid white;outline-offset:3px}.color-picker .red{background:var(--red)}.color-picker .yellow{background:var(--yellow)}.color-picker .green{background:#65bd63}.color-picker .blue{background:var(--blue)}
    @media(max-width:600px){header{height:62px;padding:0 18px}main{padding:34px 18px 50px}.table{min-height:220px;gap:22px}.mode-choice{grid-template-columns:1fr}.mode-option{min-height:80px}.setup-fields{grid-template-columns:1fr}.game-top{align-items:flex-start}.card{width:62px;height:92px;flex-basis:62px}.players{gap:6px}.player{padding:8px;font-size:12px}}
  </style>
</head>
<body>
  <header><div class="brand"><div class="brand-mark">U</div> UNO de Mesa</div><div class="local-tag">Jogo local</div></header>
  <main>
    <section class="intro" id="setup">
      <div class="eyebrow">Sem salas, sem espera</div>
      <h1>Uma mesa.<br>Todo mundo junto.</h1>
      <p>Escolha como quer jogar.</p>
      <div class="mode-choice" role="group" aria-label="Modo de jogo">
        <button class="mode-option" data-mode="bot" aria-pressed="false"><strong>Contra o bot</strong><span>Uma partida rápida contra o computador.</span></button>
        <button class="mode-option" data-mode="local" aria-pressed="false"><strong>Dois jogadores</strong><span>Revezem no mesmo celular ou computador.</span></button>
      </div>
      <div id="setup-fields" class="setup-fields hidden">
        <label id="first-label">Seu nome<input id="first-name" maxlength="18" value="Jogador 1" autocomplete="off"></label>
        <label id="second-label">Adversário<input id="second-name" maxlength="18" value="Jogador 2" autocomplete="off"></label>
      </div>
      <div class="setup-actions"><button id="start" class="action primary" disabled>Começar partida</button></div>
      <div id="notice" class="notice" aria-live="polite"></div>
    </section>

    <section id="game" class="game hidden">
      <div class="game-top"><div id="mode-label" class="mode-label"></div><button id="new-game" class="action secondary">Novo jogo</button></div>
      <div id="players" class="players"></div>
      <div class="table">
        <div class="pile"><div class="pile-label">Monte</div><button id="draw" class="card deck-card" aria-label="Comprar uma carta">UNO</button></div>
        <div class="pile"><div class="pile-label">Descarte</div><div id="top-card"></div><div id="current-color" class="current-color"></div></div>
        <div id="turn-message" class="turn-message" aria-live="polite"></div>
      </div>
      <div id="color-picker" class="color-picker hidden" aria-label="Escolha a cor"></div>
      <div class="hand-area">
        <div class="hand-heading"><h2 id="hand-title">Sua mão</h2><span id="hand-count"></span></div>
        <div id="hand" class="hand"></div>
        <div id="pass-screen" class="pass-screen hidden"><h2 id="pass-title"></h2><p>A mão fica escondida até o próximo jogador assumir.</p><button id="reveal-hand" class="action primary">Estou pronto</button></div>
        <div id="result-screen" class="result-screen hidden"><h2 id="result-title"></h2><p id="result-copy"></p><button id="play-again" class="action primary">Jogar novamente</button></div>
      </div>
    </section>
  </main>
  <script>
    const colors = ['red', 'yellow', 'green', 'blue'];
    const colorNames = {red:'Vermelho', yellow:'Amarelo', green:'Verde', blue:'Azul'};
    const symbols = {skip:'Bloqueio', reverse:'Inverter', draw2:'+2', wild:'Coringa', wild4:'+4'};
    const getElement = id => document.getElementById(id);
    let selectedMode = null;
    let gameState = null;
    let pendingWild = null;
    let nextCardId = 0;
    let botTimer = null;
    let botTurnNumber = 0;

    document.querySelectorAll('.mode-option').forEach(button => {
      button.addEventListener('click', () => selectMode(button.dataset.mode));
    });
    getElement('start').addEventListener('click', startGame);
    getElement('new-game').addEventListener('click', returnToSetup);
    getElement('play-again').addEventListener('click', startGame);
    getElement('reveal-hand').addEventListener('click', () => {
      gameState.handVisible = true;
      render();
    });
    getElement('draw').addEventListener('click', drawForCurrentPlayer);

    function selectMode(mode) {
      selectedMode = mode;
      document.querySelectorAll('.mode-option').forEach(button => {
        const selected = button.dataset.mode === mode;
        button.classList.toggle('selected', selected);
        button.setAttribute('aria-pressed', String(selected));
      });
      getElement('setup-fields').classList.remove('hidden');
      getElement('start').disabled = false;
      getElement('first-label').firstChild.textContent = mode === 'bot' ? 'Seu nome' : 'Jogador 1';
      getElement('second-label').classList.toggle('hidden', mode === 'bot');
      getElement('first-name').value = mode === 'bot' ? 'Você' : 'Jogador 1';
      getElement('second-name').value = 'Jogador 2';
    }

    function makeCard(color, value) {
      return {id: nextCardId++, color, value};
    }

    function makeDeck() {
      const deck = [];
      colors.forEach(color => {
        deck.push(makeCard(color, '0'));
        ['1','2','3','4','5','6','7','8','9','skip','reverse','draw2'].forEach(value => {
          deck.push(makeCard(color, value), makeCard(color, value));
        });
      });
      for (let index = 0; index < 4; index++) {
        deck.push(makeCard('wild', 'wild'), makeCard('wild', 'wild4'));
      }
      return shuffle(deck);
    }

    function shuffle(cards) {
      for (let index = cards.length - 1; index > 0; index--) {
        const swapIndex = Math.floor(Math.random() * (index + 1));
        [cards[index], cards[swapIndex]] = [cards[swapIndex], cards[index]];
      }
      return cards;
    }

    function drawCards(amount) {
      const cards = [];
      for (let index = 0; index < amount; index++) {
        if (!gameState.deck.length && gameState.discard.length > 1) {
          const topCard = gameState.discard.pop();
          gameState.deck = shuffle(gameState.discard);
          gameState.discard = [topCard];
        }
        if (gameState.deck.length) cards.push(gameState.deck.pop());
      }
      return cards;
    }

    function startGame() {
      if (!selectedMode) return;
      clearTimeout(botTimer);
      nextCardId = 0;
      const firstName = getElement('first-name').value.trim() || (selectedMode === 'bot' ? 'Você' : 'Jogador 1');
      const secondName = selectedMode === 'bot' ? 'Bot' : (getElement('second-name').value.trim() || 'Jogador 2');
      gameState = {
        mode: selectedMode,
        players: [{name:firstName}, {name:secondName}],
        deck: [], hands: [[], []], discard: [], currentColor: null,
        turn: 0, direction: 1, drawnCardId: null, status: 'playing',
        handVisible: true, message: 'Sua vez. Escolha uma carta ou compre do monte.', winner: null
      };
      gameState.deck = makeDeck();
      gameState.hands = [drawCards(7), drawCards(7)];
      let openingCard;
      do {
        openingCard = gameState.deck.pop();
        if (openingCard.color === 'wild') gameState.deck.unshift(openingCard);
      } while (openingCard.color === 'wild');
      gameState.discard.push(openingCard);
      gameState.currentColor = openingCard.color;
      getElement('setup').classList.add('hidden');
      getElement('game').classList.remove('hidden');
      render();
    }

    function isHumanTurn() {
      return gameState.mode === 'local' || gameState.turn === 0;
    }

    function canPlay(card, hand) {
      const topCard = gameState.discard[gameState.discard.length - 1];
      if (card.value === 'wild4' && hand.some(item => item.color === gameState.currentColor)) return false;
      return card.color === 'wild' || card.color === gameState.currentColor || card.value === topCard.value;
    }

    function advanceTurn(steps = 1) {
      gameState.turn = (gameState.turn + gameState.direction * steps + gameState.players.length * steps) % gameState.players.length;
      gameState.drawnCardId = null;
      botTurnNumber++;
    }

    function finishTurn(previousPlayer) {
      if (gameState.status === 'playing') {
        if (gameState.mode === 'local' && gameState.turn !== previousPlayer) gameState.handVisible = false;
        if (gameState.mode === 'bot') gameState.handVisible = true;
      }
      render();
    }

    function drawForCurrentPlayer() {
      if (gameState.status !== 'playing' || !isHumanTurn() || (gameState.mode === 'local' && !gameState.handVisible) || gameState.drawnCardId) return;
      const currentPlayer = gameState.turn;
      const drawn = drawCards(1)[0];
      if (!drawn) {
        gameState.message = 'O monte acabou. Sua vez passa.';
        advanceTurn();
        finishTurn(currentPlayer);
        return;
      }
      gameState.hands[currentPlayer].push(drawn);
      const playable = canPlay(drawn, gameState.hands[currentPlayer]);
      if (playable) {
        gameState.drawnCardId = drawn.id;
        gameState.message = `${gameState.players[currentPlayer].name} comprou uma carta e pode jogá-la.`;
        render();
      } else {
        gameState.message = `${gameState.players[currentPlayer].name} comprou uma carta.`;
        advanceTurn();
        finishTurn(currentPlayer);
      }
    }

    function drawForBot() {
      const botHand = gameState.hands[1];
      const drawn = drawCards(1)[0];
      if (!drawn) {
        gameState.message = 'O monte acabou. Sua vez.';
        advanceTurn();
        finishTurn(1);
        return;
      }
      botHand.push(drawn);
      if (canPlay(drawn, botHand)) {
        const color = drawn.color === 'wild' ? chooseBotColor(botHand) : null;
        gameState.message = 'O bot comprou e jogou uma carta.';
        playCardFor(1, drawn.id, color);
      } else {
        gameState.message = 'O bot comprou uma carta e passou a vez.';
        advanceTurn();
        finishTurn(1);
      }
    }

    function playCardFor(playerIndex, cardId, chosenColor) {
      const hand = gameState.hands[playerIndex];
      const cardIndex = hand.findIndex(item => item.id === cardId);
      if (cardIndex < 0) return;
      const card = hand[cardIndex];
      if (!canPlay(card, hand) || (card.color === 'wild' && !colors.includes(chosenColor))) return;
      hand.splice(cardIndex, 1);
      gameState.discard.push(card);
      gameState.currentColor = card.color === 'wild' ? chosenColor : card.color;
      gameState.drawnCardId = null;
      const playerName = gameState.players[playerIndex].name;
      gameState.message = `${playerName} jogou ${cardLabel(card)}.`;

      if (card.value === 'reverse') gameState.direction *= -1;
      if (card.value === 'draw2' || card.value === 'wild4') {
        advanceTurn();
        const target = gameState.turn;
        const penalty = card.value === 'draw2' ? 2 : 4;
        gameState.hands[target].push(...drawCards(penalty));
        gameState.message += ` ${gameState.players[target].name} compra ${penalty} e perde a vez.`;
        advanceTurn();
      } else if (card.value === 'skip') {
        advanceTurn(2);
      } else if (card.value === 'reverse' && gameState.players.length === 2) {
        advanceTurn(2);
      } else {
        advanceTurn();
      }

      if (!hand.length) {
        gameState.status = 'finished';
        gameState.winner = playerName;
        gameState.message = `${playerName} venceu!`;
      }
      finishTurn(playerIndex);
    }

    function playCard(card) {
      if (gameState.mode === 'local' && !gameState.handVisible) return;
      if (gameState.drawnCardId && card.id !== gameState.drawnCardId) return;
      if (card.color === 'wild') {
        pendingWild = {playerIndex:gameState.turn, cardId:card.id};
        const picker = getElement('color-picker');
        picker.innerHTML = '';
        colors.forEach(color => {
          const button = document.createElement('button');
          button.className = color;
          button.title = colorNames[color];
          button.setAttribute('aria-label', `Escolher ${colorNames[color]}`);
          button.addEventListener('click', () => {
            playCardFor(pendingWild.playerIndex, pendingWild.cardId, color);
            pendingWild = null;
            picker.classList.add('hidden');
          });
          picker.append(button);
        });
        picker.classList.remove('hidden');
      } else {
        playCardFor(gameState.turn, card.id, null);
      }
    }

    function chooseBotColor(hand) {
      const counts = Object.fromEntries(colors.map(color => [color, 0]));
      hand.forEach(card => { if (card.color !== 'wild') counts[card.color]++; });
      return [...colors].sort((first, second) => counts[second] - counts[first])[0];
    }

    function botMove() {
      if (!gameState || gameState.status !== 'playing' || gameState.mode !== 'bot' || gameState.turn !== 1) return;
      const botHand = gameState.hands[1];
      const playable = botHand.filter(card => canPlay(card, botHand));
      if (!playable.length) {
        drawForBot();
        return;
      }
      playable.sort((first, second) => botScore(second, botHand) - botScore(first, botHand));
      const card = playable[0];
      const color = card.color === 'wild' ? chooseBotColor(botHand) : null;
      playCardFor(1, card.id, color);
    }

    function botScore(card, hand) {
      const actionScores = {skip:4, reverse:4, draw2:5, wild:3, wild4:6};
      const colorCount = hand.filter(item => item.color === card.color).length;
      return (actionScores[card.value] || 0) + (card.color === 'wild' ? 0 : colorCount);
    }

    function cardLabel(card) {
      return symbols[card.value] || card.value;
    }

    function createCardElement(card, isPlayable) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = `card ${card.color} ${isPlayable ? 'playable' : 'unplayable'}`;
      button.textContent = cardLabel(card);
      button.title = `${card.color === 'wild' ? 'Coringa' : colorNames[card.color]}: ${cardLabel(card)}`;
      button.disabled = !isPlayable;
      if (isPlayable) button.addEventListener('click', () => playCard(card));
      return button;
    }

    function render() {
      if (!gameState) return;
      getElement('mode-label').textContent = gameState.mode === 'bot' ? 'Contra o bot' : 'Dois jogadores no mesmo dispositivo';
      getElement('players').innerHTML = '';
      gameState.players.forEach((player, index) => {
        const badge = document.createElement('div');
        badge.className = `player ${gameState.turn === index && gameState.status === 'playing' ? 'active' : ''}`;
        badge.textContent = player.name;
        const count = document.createElement('b');
        count.textContent = `${gameState.hands[index].length} cartas`;
        badge.append(' ', count);
        getElement('players').append(badge);
      });

      const topCard = gameState.discard[gameState.discard.length - 1];
      getElement('top-card').innerHTML = '';
      const topElement = document.createElement('div');
      topElement.className = `card top-card ${topCard.color}`;
      topElement.textContent = cardLabel(topCard);
      getElement('top-card').append(topElement);
      getElement('current-color').textContent = `Cor atual: ${colorNames[gameState.currentColor]}`;
      getElement('turn-message').textContent = gameState.message;
      getElement('hand-count').textContent = `${gameState.hands[gameState.turn].length} cartas`;

      const isBotTurn = gameState.mode === 'bot' && gameState.turn === 1 && gameState.status === 'playing';
      const waitingForPass = gameState.mode === 'local' && gameState.status === 'playing' && !gameState.handVisible;
      const hand = getElement('hand');
      hand.innerHTML = '';
      hand.classList.toggle('hidden', waitingForPass || gameState.status === 'finished');
      getElement('pass-screen').classList.toggle('hidden', !waitingForPass);
      getElement('result-screen').classList.toggle('hidden', gameState.status !== 'finished');
      getElement('hand-title').textContent = gameState.status === 'finished' ? 'Partida encerrada' : `Mão de ${gameState.players[gameState.turn].name}`;
      getElement('hand-count').classList.toggle('hidden', gameState.status === 'finished');
      getElement('pass-title').textContent = `Passe o aparelho para ${gameState.players[gameState.turn].name}`;
      getElement('result-title').textContent = gameState.winner ? `${gameState.winner} venceu!` : 'Fim de jogo';
      getElement('result-copy').textContent = 'A mesa está pronta para outra partida.';

      const canInteract = gameState.status === 'playing' && isHumanTurn() && !waitingForPass;
      getElement('draw').disabled = !canInteract || Boolean(gameState.drawnCardId);
      getElement('color-picker').classList.add('hidden');
      if (canInteract) {
        gameState.hands[gameState.turn].forEach(card => {
          const legal = canPlay(card, gameState.hands[gameState.turn]);
          const isAllowed = legal && (!gameState.drawnCardId || gameState.drawnCardId === card.id);
          hand.append(createCardElement(card, isAllowed));
        });
      }
      if (isBotTurn && botTurnNumber !== gameState.scheduledBotTurn) {
        gameState.scheduledBotTurn = botTurnNumber;
        clearTimeout(botTimer);
        botTimer = setTimeout(botMove, 750);
      }
    }

    function returnToSetup() {
      clearTimeout(botTimer);
      gameState = null;
      getElement('game').classList.add('hidden');
      getElement('setup').classList.remove('hidden');
      getElement('notice').textContent = '';
    }
  </script>
</body>
</html>'''


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
