# Live objects over Flight: Bun on tosh ↔ Node on renegade

The client opens a counter on the server. It adds 3 and 4, reads one item, then releases the counter.
The server calls the client's `double(7)` and delivers 14 through both an outstanding promise and
the second iterator item. Finally the server exits during a call while a promise and `next()` are blocked.
The client asserts each result, including all three disconnect errors.

## Run

Use two trusted machines with the same checkout. Run from `proto/flight.ilk` on each, with
[tailcat v0.8.0](https://github.com/tailscale/tailcat/releases/tag/v0.8.0) on PATH (`tailcat version`).
The demo needs only [js/flight.mjs](../js/flight.mjs), `bin/wasm32/encode.wasm` and the two `.mjs` files here.
No npm install for the demo. Tested with Bun 1.3.5 (Linux x64 baseline) and Node 26.13.0 (Linux arm64).

1. Client, once: `tailcat genkey --client --key=flight-demo`. Give only its **public** `nodekey:…`
   output to the server operator over authenticated SSH. Keep the private key on the client.
2. Server, in Bash, paste that public key at the prompt:

   ```bash
   read -rp 'Allowed client public key: ' allowed
   [[ $allowed =~ ^nodekey:[[:xdigit:]]{64}$ ]] || exit 1
   umask 077
   dir=$(mktemp -d)
   echo "$dir"
   tailcat serve --key=new --json --allow="$allowed" exec -- \
     node demo/tailcat.mjs serve "$allowed" >"$dir/server.json" 2>"$dir/server.log"
   ```

3. Client, set `server` to the verified SSH host and `dir` to the printed temporary path. Run:

   ```bash
   ssh "$server" "cat '$dir/server.json'" |
     python3 -c 'import json,sys; print(json.load(sys.stdin)["listenAddr"])' |
     bun demo/tailcat.mjs call flight-demo
   ```

   Expect two `sampled:` lines, ending with `EOF rejected promise, next, in-flight and subsequent calls`.
   The 30-second watchdog bounds the demo. Stop the listener with Ctrl-C on the server, then
   `rm "$dir/server.json" "$dir/server.log"` and `rmdir "$dir"`.

**Trust.** One duplex tunnel suffices. The server requires `--allow` and the exec child compares
`TAILCAT_PEER_KEY` to the same public key before exporting a root. The client authenticates the
ephemeral server by the WireGuard key and PSK in the address obtained through SSH. No second
listener or reverse allowlist: callbacks use that authenticated connection. Tailcat uses its own
WireGuard transport, not tailnet ACLs. The address is a secret, including in server logs and briefly
in the tailcat client's argv; use trusted hosts. Never commit the address, logs or private keys.

## Wire and lifetime

[peer.mjs](peer.mjs) calls the [existing encoder](../js/README.md) on **every** frame, including
method arguments, errors and control messages. Each frame is one complete Flight document
`[op, id, target, model, refs]`, base64 plus LF so raw text rows can contain newlines. Text ids
restart per frame. JS reads the byte-counted text rows and model JSON, restores Flight escapes
and special numbers, and fills null placeholders from `[path, key]` pairs. Paths are arrays of
own keys or indices, including `[]` for the entire model. Application strings like `$@1` stay data.

- Each side sends `model` for `root`. `expose({name: fn})` grants only those closures, via a
  fresh `h` handle per occurrence. `call` has a fresh `c` id, target `[handle, name]` and argument
  array. One `model` or redacted `error` settles it. `release` deletes the handle at the owner;
  already dispatched calls can finish. Handles are scoped to the connection.
- JS registers `p` promises and `s` async sequences, sends the containing document first, then
  schedules one model/error per promise and ordered models followed by close/error per sequence.
  Different producers can interleave. EOF rejects outstanding slots, revokes handles and requests
  iterator return; arbitrary user work need not stop. The demo uses single-consumer eager iteration
  without backpressure, quotas or non-void return values. Use finite data and trusted methods.
- This is a **duplex extension**, not React's native multipart reply or a React client transport.
  Inline scalar arguments follow `encodeReply`; longer strings use Wasm's ordinary text rows.
  Unlike the original arena-tag proposal, path metadata keeps the checked Wasm module and its
  basic arena unchanged. JS owns live identities and scheduling; Wasm only sees plain data.
  The raw React `$@`, `x/X/R`, `C`, `E` trace law is checked separately. At the pin even short
  bare string stream items can use `T`; the inline trace fixture wraps its string in an array.

## Evidence and replay

[Draft laws](../laws/holes.ilk.lean): Lean proves terminal slots cannot transition and revoked
handles fail the dispatch predicate **in the definitions**. The [React harness](../ref/react/holes.mjs)
compares an inline Wasm argument array with `encodeReply` and `decodeReply`, then emits Lean
examples from two production traces (resolved/late promises, rejection, iterator, iterable and
readable stream). Lean checks both and six truncated, repeated or reordered variants.

```bash
npm ci --prefix ref/react --ignore-scripts
examples=$(mktemp)
NODE_ENV=production node --conditions=react-server ref/react/holes.mjs >"$examples" &&
  cat laws/holes.ilk.lean "$examples" | lean --stdin
rm "$examples"
node ref/peer.mjs
bun ref/peer.mjs
```

2026-12-12: sampled on tosh (Lean 4.34.0, Node 26.13.0, [pinned React](../README.md#the-anchor-which-react-and-why-npm-instead-of-a-build)).
Both runtimes passed [the stale-handle test](../ref/peer.mjs); the two-host run above passed on
tosh and renegade. Assumes trusted well-formed frames, ordered delivery, eventual EOF on loss,
the host JS/WebAssembly engines and tailcat authentication. No proof of JS, network or machine
code against these draft laws; no law ratification.
