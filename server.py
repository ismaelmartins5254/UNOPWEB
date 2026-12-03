from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
import asyncio
import json

from app import PAGE

app = FastAPI(title="UNO de Mesa Online")
rooms: dict[str, dict[str, WebSocket]] = {}
room_states: dict[str, dict] = {}
room_owners: dict[str, str] = {}


async def broadcast(room: str, payload: dict, sender: WebSocket | None = None):
    dead = []
    for ws in rooms.get(room, {}).values():
        if ws is sender:
            continue
        try:
            await ws.send_json(payload)
        except Exception:
            dead.append(ws)
    for ws in dead:
        await disconnect(room, ws)


async def disconnect(room: str, ws: WebSocket):
    for name, conn in list(rooms.get(room, {}).items()):
        if conn is ws:
            del rooms[room][name]
            if room_owners.get(room) == name:
                room_owners.pop(room, None)
    if room in rooms and not rooms[room]:
        rooms.pop(room, None)
        room_states.pop(room, None)
        room_owners.pop(room, None)


@app.get("/health")
async def health():
    return {"status": "ok", "rooms": len(rooms)}


@app.get("/", response_class=HTMLResponse)
async def index():
    online_js = r'''
<script>
(() => {
  let onlineMode = false;
  let socket = null;
  let roomCode = '';
  let playerName = 'Jogador';
  let roomOwner = '';
  let localPlayerIndex = -1;

  const setupFields = getElement('setup-fields');
  const codeLabel = document.createElement('label');
  codeLabel.id = 'room-label';
  codeLabel.innerHTML = 'Código da sala <input id="room-code" maxlength="6" placeholder="Ex: UNO123" autocomplete="off">';
  setupFields.append(codeLabel);

  const startRoomButton = document.createElement('button');
  startRoomButton.id = 'start-room';
  startRoomButton.className = 'action primary hidden';
  startRoomButton.textContent = 'Iniciar jogo';
  document.querySelector('.setup-actions').append(startRoomButton);

  startRoomButton.addEventListener('click', () => {
    if (socket && socket.readyState === WebSocket.OPEN && playerName === roomOwner) {
      socket.send(JSON.stringify({type:'start'}));
    }
  });

  const onlineButton = document.createElement('button');
  onlineButton.className = 'mode-option';
  onlineButton.dataset.mode = 'online';
  onlineButton.setAttribute('aria-pressed', 'false');
  onlineButton.innerHTML = '<strong>Jogar online</strong><span>Crie uma sala ou entre com um código para jogar à distância.</span>';
  document.querySelector('.mode-choice').append(onlineButton);

  onlineButton.addEventListener('click', () => {
    selectedMode = 'online';
    onlineMode = true;
    document.querySelectorAll('.mode-option').forEach(button => {
      const selected = button.dataset.mode === 'online';
      button.classList.toggle('selected', selected);
      button.setAttribute('aria-pressed', String(selected));
    });
    setupFields.classList.remove('hidden');
    getElement('start').disabled = false;
    getElement('start').textContent = 'Criar ou entrar na sala';
    getElement('first-label').firstChild.textContent = 'Seu nome';
    getElement('second-label').classList.add('hidden');
    codeLabel.classList.remove('hidden');
  });

  document.querySelectorAll('.mode-option:not([data-mode="online"])').forEach(button => {
    const original = button.onclick;
    button.addEventListener('click', () => {
      onlineMode = false;
      codeLabel.classList.add('hidden');
      getElement('start').textContent = 'Começar partida';
    });
  });

  const originalStart = getElement('start');
  originalStart.addEventListener('click', event => {
    if (!onlineMode) return;
    event.preventDefault();
    event.stopImmediatePropagation();

    playerName = getElement('first-name').value.trim() || 'Jogador';
    const enteredCode = getElement('room-code').value.trim().toUpperCase();
    roomCode = enteredCode || (Math.random().toString(36).slice(2, 8).toUpperCase());
    if (socket) socket.close();

    const protocol = location.protocol === 'https:' ? 'wss:' : 'ws:';
    socket = new WebSocket(`${protocol}//${location.host}/ws/${roomCode}?name=${encodeURIComponent(playerName)}`);

    socket.onopen = () => {
      getElement('notice').textContent = `Sala ${roomCode} aberta. Compartilhe o código.`;
      socket.send(JSON.stringify({type:'presence', name:playerName}));
    };

    socket.onmessage = event => {
      const message = JSON.parse(event.data);
      if (message.type === 'room') {
        roomOwner = message.owner || '';
        localPlayerIndex = message.players.indexOf(playerName);
        const isOwner = playerName === roomOwner;
        startRoomButton.classList.toggle('hidden', !isOwner || message.players.length < 2);
        getElement('notice').textContent = isOwner
          ? `Sala ${roomCode} — jogadores: ${message.players.join(', ')}`
          : `Sala ${roomCode} — aguarde o criador iniciar. Jogadores: ${message.players.join(', ')}`;
        if (message.state) {
          gameState = message.state;
          getElement('setup').classList.add('hidden');
          getElement('game').classList.remove('hidden');
          render();
        } else if (message.players.length === 1) {
          getElement('notice').textContent = `Sala ${roomCode} criada. Aguarde alguém entrar ou abra a sala em outra aba.`;
        }
      }
      if (message.type === 'start') {
        if (playerName === roomOwner) {
          selectedMode = 'online';
          nextCardId = 0;
          gameState = {
            mode: 'online',
            players: message.players.map(name => ({name})),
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
          syncOnlineState();
        } else {
          getElement('notice').textContent = 'O criador iniciou a partida. Aguarde...';
        }
      }
      if (message.type === 'state') {
        gameState = message.state;
        getElement('setup').classList.add('hidden');
        getElement('game').classList.remove('hidden');
        render();
      }
    };

    socket.onerror = () => { getElement('notice').textContent = 'Não foi possível conectar à sala.'; };
    socket.onclose = () => { if (onlineMode) getElement('notice').textContent = 'Conexão encerrada.'; };
  }, true);

  const originalIsHumanTurn = isHumanTurn;
  isHumanTurn = function() {
    if (gameState && gameState.mode === 'online') {
      return gameState.turn === localPlayerIndex;
    }
    return originalIsHumanTurn();
  };

  function syncOnlineState() {
    if (onlineMode && socket && socket.readyState === WebSocket.OPEN) {
      socket.send(JSON.stringify({type:'state', state:gameState}));
    }
  }

  const originalDraw = drawForCurrentPlayer;
  drawForCurrentPlayer = function(...args) {
    originalDraw(...args);
    syncOnlineState();
  };

  const originalPlayCardFor = playCardFor;
  playCardFor = function(...args) {
    originalPlayCardFor(...args);
    syncOnlineState();
  };

  const originalReturnToSetup = returnToSetup;
  returnToSetup = function(...args) {
    if (socket) socket.close();
    onlineMode = false;
    roomCode = '';
    originalReturnToSetup(...args);
  };
})();
</script>
'''
    # Insert multiplayer code immediately before the closing body tag.
    html = PAGE.replace('</body>', online_js + '</body>', 1)
    return HTMLResponse(html)


@app.websocket("/ws/{room}")
async def websocket_room(websocket: WebSocket, room: str, name: str = "Jogador"):
    room = room.upper().strip()[:12] or "UNO"
    await websocket.accept()
    rooms.setdefault(room, {})
    if room not in room_owners:
        room_owners[room] = name
    rooms[room][name] = websocket

    def room_payload():
        return {
            "type": "room",
            "players": list(rooms[room].keys()),
            "owner": room_owners.get(room),
            "state": room_states.get(room),
        }

    await websocket.send_json(room_payload())
    await broadcast(room, room_payload(), websocket)

    try:
        while True:
            message = await websocket.receive_json()
            if message.get("type") == "state":
                state = message.get("state")
                if isinstance(state, dict):
                    room_states[room] = state
                    await broadcast(room, {"type": "state", "state": state}, websocket)
            elif message.get("type") == "start":
                if room_owners.get(room) == name:
                    await broadcast(room, {"type": "start", "players": list(rooms[room].keys())})
                    await websocket.send_json({"type": "start", "players": list(rooms[room].keys())})
            elif message.get("type") == "presence":
                await broadcast(room, room_payload(), websocket)
    except (WebSocketDisconnect, Exception):
        await disconnect(room, websocket)
        await broadcast(room, {
            "type": "room",
            "players": list(rooms[room].keys()) if room in rooms else [],
            "owner": room_owners.get(room),
            "state": room_states.get(room),
        })
