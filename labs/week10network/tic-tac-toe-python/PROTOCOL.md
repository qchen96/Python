# TTT/1 — the Tic-Tac-Toe wire protocol (version 1)

This document is the **contract** between every client and every server in this
project. The Python and Java programs were written separately from this
document; neither one imports code from the other. If you write a client in C#,
Go, JavaScript or Rust that follows this page, it will work with both servers.

## 1. Transport

| Item | Value |
|---|---|
| Game connection | **TCP**, default port **5612** |
| Server discovery | **UDP**, default port **5613** (optional; see section 6) |
| Character encoding | UTF-8 |
| Framing | **one JSON object per line**, terminated by `\n` (byte 0x0A). A trailing `\r` is ignored, blank lines are ignored. |
| Maximum line length | 4096 bytes (longer lines are a protocol error) |

This style is called *newline-delimited JSON* (NDJSON or "JSON Lines").
TCP is a **byte stream**, not a message stream: one `recv()` may return half a
message, or three messages at once. The newline tells the receiver where each
message ends. JSON strings escape a newline as `\n` (two characters), so a raw
newline byte can never appear *inside* a message.

Every message is a JSON object with a string field `"type"`. Field names are
case-sensitive. Receivers must ignore fields they do not recognise (so later
versions can add fields without breaking old programs).

## 2. Board representation

The board is a 9-character string, read row by row, with `X`, `O` or `.`
(empty). Cells are numbered 0–8:

```
 0 | 1 | 2
---+---+---
 3 | 4 | 5          "X.O.X...O"  means   X | . | O
---+---+---                                . | X | .
 6 | 7 | 8                                 . | . | O
```

(The terminal clients show cells as 1–9 to humans and subtract 1 before
sending. The protocol itself always uses 0–8.)

## 3. Client → server messages

| type | fields | meaning |
|---|---|---|
| `HELLO` | `name` (string, ≤ 20 chars), `version` (integer, must be `1`) | First message on every connection. |
| `MOVE` | `cell` (integer 0–8) | Place my mark on `cell`. |
| `QUIT` | — | I am leaving. The server closes the connection. |

## 4. Server → client messages

| type | fields | meaning |
|---|---|---|
| `WELCOME` | `server` (string), `version` (integer) | Reply to a valid `HELLO`. |
| `WAITING` | — | You are in the lobby; no opponent yet. |
| `START` | `game` (integer), `mark` (`"X"` or `"O"`), `opponent` (string) | A game has begun. X always moves first. |
| `STATE` | `board` (9-char string), `turn` (`"X"` or `"O"`) | Current board and whose turn it is. Sent at the start and after every legal move. |
| `ERROR` | `message` (string) | Your last message was rejected. The game state did not change. Unless the error was in the handshake, the connection stays open. |
| `GAME_OVER` | `winner` (`"X"`, `"O"` or `null`), `reason` (`"win"`, `"draw"` or `"opponent_left"`), `board` (9-char string) | The game has ended. Both sides then close the connection. |

## 5. Rules the server enforces

1. The first message must be `HELLO` with `version` 1, sent within 30 seconds,
   otherwise the server sends `ERROR` and closes the connection.
2. Clients are paired in arrival order: the first waiting client becomes **X**,
   the next one becomes **O**. Many games may run at the same time.
3. A `MOVE` is rejected with `ERROR` if: the client is not in a game yet, it is
   not the client's turn, `cell` is not an integer from 0 to 8 (JSON `true`,
   `4.0` and `"4"` are all rejected), or the cell is occupied.
4. After a winning move or when the board is full, both players get
   `GAME_OVER` (no final `STATE`; `GAME_OVER` carries the final board).
5. If a player disconnects (or sends `QUIT`, or is idle longer than the
   server's idle timeout, default 300 s) during a game, the other player gets
   `GAME_OVER` with `reason: "opponent_left"` and is declared the winner.
6. Unknown message types get an `ERROR` but do not close the connection.

## 6. LAN discovery (UDP)

To find servers without typing an IP address, a client sends a UDP datagram to
the **broadcast address** `255.255.255.255`, port 5613 (and, as a fallback that
always works on one machine, to `127.0.0.1`, port 5613):

```json
{"type":"DISCOVER","version":1}
```

Every server that hears it replies, by unicast UDP, to the address and port the
request came from:

```json
{"type":"SERVER_INFO","name":"Room 1","tcp_port":5612,"version":1}
```

The client waits about 1.5 seconds, collects the replies, and connects by TCP to
the **source IP address of the reply** and the advertised `tcp_port`. A UDP
datagram is a complete message, so no newline framing is needed here.

Discovery is a convenience only. Broadcasts do not cross routers and are often
blocked on campus or guest Wi-Fi, so every client also accepts
`--host` and `--port`.

## 7. Example session

```
C1 → S   {"type":"HELLO","name":"Ada","version":1}
S  → C1  {"type":"WELCOME","server":"Tic-Tac-Toe Python server","version":1}
S  → C1  {"type":"WAITING"}
C2 → S   {"type":"HELLO","name":"Grace","version":1}
S  → C2  {"type":"WELCOME","server":"Tic-Tac-Toe Python server","version":1}
S  → C1  {"type":"START","game":1,"mark":"X","opponent":"Grace"}
S  → C2  {"type":"START","game":1,"mark":"O","opponent":"Ada"}
S  → C1,C2 {"type":"STATE","board":".........","turn":"X"}
C1 → S   {"type":"MOVE","cell":4}
S  → C1,C2 {"type":"STATE","board":"....X....","turn":"O"}
C2 → S   {"type":"MOVE","cell":4}
S  → C2  {"type":"ERROR","message":"cell 4 is already taken"}
C2 → S   {"type":"MOVE","cell":0}
S  → C1,C2 {"type":"STATE","board":"O...X....","turn":"X"}
   ... more moves ...
S  → C1,C2 {"type":"GAME_OVER","winner":"X","reason":"win","board":"OO.OX.XXX"}
```

You can type these lines by hand: `ncat localhost 5612` (Nmap's ncat),
`nc localhost 5612`, or the project's own `python python/raw_client.py` (see README).
