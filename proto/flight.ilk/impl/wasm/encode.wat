;; encode.wat: React Flight's encoder (the basic subset, laws/*.ilk.lean) as one WebAssembly module. The source of
;; impl/wasm/encode.ilk.wasm.htm: `ilk wasm --accept` writes that listing from this file, and `ilk wasm --check` refuses
;; the two when their bytes differ (ilk/mc/wasmgate.py). Read the README's "The input arena" and ref/flight_ref.py first.
;;
;; Memory (one memory, exported):
;;   0      DIG     "00".."99"                    \
;;   256    HEX     "0123456789abcdef"             |  constant data, written by ref/wasm/tables.py
;;   288    LIT     null true false ... "$-0"      |
;;   384    ESC     per ASCII byte: 0, 'u' or the escape letter
;;   1024   G       Schubfach's g(k), k = -324..292, 16 bytes each
;;   11264  STACK   64 levels x 8 bytes: values left (i32), kind (u8), first (u8)
;;   11776  SCR     32 bytes of scratch for digits (they are written backwards, ending at 11808)
;;   65536  ARENA   the input arena, written by the host after `prepare`
;;   OUT    the output, after the arena (16-aligned), grown with memory.grow when a token would not fit
;;
;; Calls: prepare(arena bytes) -> ARENA; the host writes the arena there; start(chunk) -> 0, or 1 for a bad header;
;; then next() -> n until it returns 0: each call leaves n bytes at out(), at least `chunk` unless it is the last, and
;; the bytes of all calls joined are encode(arena). number(bits) -> n writes one number's text at out() (for tests).
;; The arena must be well-formed (flight_ref.validate); the JS host (js/flight.mjs) builds only well-formed ones. On any
;; other input the module stays inside its memory (WebAssembly's bounds) and every loop ends (each step moves forward).
(module
  (memory (export "memory") 2)
  (global $alen (mut i32) (i32.const 0))
  (global $nodes (mut i32) (i32.const 0))
  (global $n (mut i32) (i32.const 0))
  (global $heap (mut i32) (i32.const 0))
  (global $i (mut i32) (i32.const 0))
  (global $pass (mut i32) (i32.const 0))
  (global $tid (mut i32) (i32.const 0))
  (global $sp (mut i32) (i32.const 0))
  (global $out (mut i32) (i32.const 0))
  (global $cap (mut i32) (i32.const 0))
  (global $chunk (mut i32) (i32.const 0))

  ;; ---------------------------------------------------------------------------------------------- host interface
  (func $prepare (export "prepare") (param $len i32) (result i32)
    (global.set $alen (local.get $len))
    (global.set $out (i32.and (i32.add (i32.add (i32.const 65536) (local.get $len)) (i32.const 79)) (i32.const -16)))
    (global.set $cap (i32.const 0))
    (call $ensure (global.get $out) (i64.const 65536))
    (i32.const 65536))

  (func $start (export "start") (param $chunk i32) (result i32)
    (local $n i32)
    (if (i32.lt_u (global.get $alen) (i32.const 16)) (then (return (i32.const 1))))
    (if (i32.ne (i32.load (i32.const 65536)) (i32.const 0x31544c46)) (then (return (i32.const 1))))
    (local.set $n (i32.load (i32.const 65540)))
    (if (i32.ge_u (local.get $n) (i32.const 0x8000000)) (then (return (i32.const 1))))
    (if (i32.eqz (local.get $n)) (then (return (i32.const 1))))
    (if (i64.ne (i64.add (i64.add (i64.const 16) (i64.mul (i64.extend_i32_u (local.get $n)) (i64.const 16)))
                         (i64.extend_i32_u (i32.load (i32.const 65544))))
                (i64.extend_i32_u (global.get $alen)))
      (then (return (i32.const 1))))
    (global.set $n (local.get $n))
    (global.set $nodes (i32.const 65552))
    (global.set $heap (i32.add (i32.const 65552) (i32.shl (local.get $n) (i32.const 4))))
    (global.set $i (i32.const 0))
    (global.set $pass (i32.const 0))
    (global.set $tid (i32.const 0))
    (global.set $sp (i32.const 0))
    (global.set $chunk (select (local.get $chunk) (i32.const 1) (local.get $chunk)))
    (i32.const 0))

  (func (export "out") (result i32) (global.get $out))

  (func (export "number") (param $bits i64) (result i32)
    (call $ensure (global.get $out) (i64.const 64))
    (i32.sub (call $num (global.get $out) (local.get $bits)) (global.get $out)))

  ;; Make room for `need` more bytes at `pos`, growing the memory; 16 bytes of slack stay beyond $cap.
  (func $ensure (param $pos i32) (param $need i64)
    (local $end i64) (local $have i64)
    (local.set $end (i64.add (i64.add (i64.extend_i32_u (local.get $pos)) (local.get $need)) (i64.const 16)))
    (if (i64.le_u (local.get $end) (i64.extend_i32_u (global.get $cap))) (then (return)))
    (local.set $have (i64.shl (i64.extend_i32_u (memory.size)) (i64.const 16)))
    (if (i64.gt_u (local.get $end) (local.get $have))
      (then
        (if (i32.lt_s
              (memory.grow (i32.wrap_i64 (i64.shr_u (i64.add (i64.sub (local.get $end) (local.get $have)) (i64.const 65535))
                                                    (i64.const 16))))
              (i32.const 0))
          (then unreachable))))
    (global.set $cap (i32.sub (i32.shl (memory.size) (i32.const 16)) (i32.const 16))))

  ;; ---------------------------------------------------------------------------------------------- next()
  (func $next (export "next") (result i32)
    (local $pos i32) (local $i i32) (local $p i32) (local $tag i32) (local $a i32) (local $src i32) (local $top i32)
    (local $rem i32)
    (local.set $pos (global.get $out))
    (local.set $i (global.get $i))
    ;; pass 0: the text rows, a flat scan of the string nodes
    (if (i32.eqz (global.get $pass))
      (then
        (block $scanned
          (loop $scan
            (br_if $scanned (i32.ge_u (local.get $i) (global.get $n)))
            (local.set $p (i32.add (global.get $nodes) (i32.shl (local.get $i) (i32.const 4))))
            (local.set $i (i32.add (local.get $i) (i32.const 1)))
            (if (i32.eq (i32.load8_u (local.get $p)) (i32.const 4))
              (then
                (local.set $a (i32.load offset=4 (local.get $p)))
                (local.set $src (i32.add (global.get $heap) (i32.load offset=8 (local.get $p))))
                (if (call $textrow (local.get $src) (local.get $a))
                  (then
                    (call $ensure (local.get $pos) (i64.add (i64.extend_i32_u (local.get $a)) (i64.const 32)))
                    (global.set $tid (i32.add (global.get $tid) (i32.const 1)))
                    (local.set $pos (call $hex (local.get $pos) (global.get $tid)))
                    (i32.store16 (local.get $pos) (i32.const 0x543a))
                    (local.set $pos (call $hex (i32.add (local.get $pos) (i32.const 2)) (local.get $a)))
                    (i32.store8 (local.get $pos) (i32.const 44))
                    (local.set $pos (i32.add (local.get $pos) (i32.const 1)))
                    (memory.copy (local.get $pos) (local.get $src) (local.get $a))
                    (local.set $pos (i32.add (local.get $pos) (local.get $a)))))))
            (br_if $scan (i32.lt_u (i32.sub (local.get $pos) (global.get $out)) (global.get $chunk)))
            (global.set $i (local.get $i))
            (return (i32.sub (local.get $pos) (global.get $out)))))
        (call $ensure (local.get $pos) (i64.const 2))
        (i32.store16 (local.get $pos) (i32.const 0x3a30))
        (local.set $pos (i32.add (local.get $pos) (i32.const 2)))
        (local.set $i (i32.const 0))
        (global.set $tid (i32.const 0))
        (global.set $pass (i32.const 1))))
    ;; pass 1: row 0, the value in pre-order with a stack of open containers
    (if (i32.eq (global.get $pass) (i32.const 1))
      (then
        (block $done
          (loop $node
            (br_if $done (i32.ge_u (local.get $i) (global.get $n)))
            (local.set $p (i32.add (global.get $nodes) (i32.shl (local.get $i) (i32.const 4))))
            (local.set $i (i32.add (local.get $i) (i32.const 1)))
            (local.set $tag (i32.load8_u (local.get $p)))
            (local.set $a (i32.load offset=4 (local.get $p)))
            (call $ensure (local.get $pos)
              (i64.add (select (i64.mul (i64.extend_i32_u (local.get $a)) (i64.const 6)) (i64.const 0)
                               (i32.or (i32.eq (local.get $tag) (i32.const 4)) (i32.eq (local.get $tag) (i32.const 8))))
                       (i64.const 104)))
            ;; a comma before every member and every item but the first
            (if (global.get $sp)
              (then
                (local.set $top (i32.add (i32.const 11256) (i32.shl (global.get $sp) (i32.const 3))))
                (if (i32.or (i32.eq (local.get $tag) (i32.const 8)) (i32.eq (i32.load8_u offset=4 (local.get $top)) (i32.const 5)))
                  (then
                    (if (i32.load8_u offset=5 (local.get $top))
                      (then (i32.store8 offset=5 (local.get $top) (i32.const 0)))
                      (else
                        (i32.store8 (local.get $pos) (i32.const 44))
                        (local.set $pos (i32.add (local.get $pos) (i32.const 1)))))))))
            (block $value
              (block $open
                (block $string
                  (block $key
                    (block $number
                      (block $undef
                        (block $true
                          (block $false
                            (block $null
                              (br_table $null $false $true $number $string $open $open $undef $key $value (local.get $tag)))
                            (local.set $pos (call $lit (local.get $pos) (i32.const 288) (i32.const 4)))
                            (br $value))
                          (local.set $pos (call $lit (local.get $pos) (i32.const 296) (i32.const 5)))
                          (br $value))
                        (local.set $pos (call $lit (local.get $pos) (i32.const 292) (i32.const 4)))
                        (br $value))
                      (local.set $pos (call $lit (local.get $pos) (i32.const 301) (i32.const 12)))
                      (br $value))
                    (local.set $pos (call $num (local.get $pos) (i64.load offset=8 (local.get $p))))
                    (br $value))
                  ;; a key: quoted, never escaped with $ or outlined, then a colon; no value is complete yet
                  (local.set $pos (call $quote (local.get $pos) (i32.add (global.get $heap) (i32.load offset=8 (local.get $p)))
                                    (local.get $a) (i32.const 0)))
                  (i32.store8 (local.get $pos) (i32.const 58))
                  (local.set $pos (i32.add (local.get $pos) (i32.const 1)))
                  (br $node))
                ;; a string: a reference to its text row, or quoted, with one more $ if it starts with $
                (local.set $src (i32.add (global.get $heap) (i32.load offset=8 (local.get $p))))
                (if (call $textrow (local.get $src) (local.get $a))
                  (then
                    (global.set $tid (i32.add (global.get $tid) (i32.const 1)))
                    (i32.store16 (local.get $pos) (i32.const 0x2422))
                    (local.set $pos (call $hex (i32.add (local.get $pos) (i32.const 2)) (global.get $tid)))
                    (i32.store8 (local.get $pos) (i32.const 34))
                    (local.set $pos (i32.add (local.get $pos) (i32.const 1))))
                  (else
                    (local.set $pos (call $quote (local.get $pos) (local.get $src) (local.get $a)
                                      (i32.and (i32.ne (local.get $a) (i32.const 0))
                                               (i32.eq (i32.load8_u (local.get $src)) (i32.const 36)))))))
                (br $value))
              ;; an array (5) or an object (6): empty, or opened and pushed
              (if (i32.eqz (local.get $a))
                (then
                  (i32.store16 (local.get $pos)
                    (select (i32.const 0x5d5b) (i32.const 0x7d7b) (i32.eq (local.get $tag) (i32.const 5))))
                  (local.set $pos (i32.add (local.get $pos) (i32.const 2)))
                  (br $value)))
              (i32.store8 (local.get $pos) (select (i32.const 91) (i32.const 123) (i32.eq (local.get $tag) (i32.const 5))))
              (local.set $pos (i32.add (local.get $pos) (i32.const 1)))
              (global.set $sp (i32.add (global.get $sp) (i32.const 1)))
              (local.set $top (i32.add (i32.const 11256) (i32.shl (global.get $sp) (i32.const 3))))
              (i32.store (local.get $top) (local.get $a))
              (i32.store16 offset=4 (local.get $top) (i32.or (local.get $tag) (i32.const 0x100)))
              (br $node))
            ;; a value is complete: close every container it was the last value of
            (block $closed
              (loop $close
                (br_if $closed (i32.eqz (global.get $sp)))
                (local.set $top (i32.add (i32.const 11256) (i32.shl (global.get $sp) (i32.const 3))))
                (local.set $rem (i32.sub (i32.load (local.get $top)) (i32.const 1)))
                (i32.store (local.get $top) (local.get $rem))
                (br_if $closed (local.get $rem))
                (i32.store8 (local.get $pos)
                  (select (i32.const 93) (i32.const 125) (i32.eq (i32.load8_u offset=4 (local.get $top)) (i32.const 5))))
                (local.set $pos (i32.add (local.get $pos) (i32.const 1)))
                (global.set $sp (i32.sub (global.get $sp) (i32.const 1)))
                (br $close)))
            (br_if $node (i32.lt_u (i32.sub (local.get $pos) (global.get $out)) (global.get $chunk)))
            (global.set $i (local.get $i))
            (return (i32.sub (local.get $pos) (global.get $out)))))
        (i32.store8 (local.get $pos) (i32.const 10))
        (local.set $pos (i32.add (local.get $pos) (i32.const 1)))
        (global.set $pass (i32.const 2))))
    (global.set $i (local.get $i))
    (i32.sub (local.get $pos) (global.get $out)))

  ;; ---------------------------------------------------------------------------------------------- pieces
  (func $lit (param $pos i32) (param $at i32) (param $len i32) (result i32)
    (memory.copy (local.get $pos) (local.get $at) (local.get $len))
    (i32.add (local.get $pos) (local.get $len)))

  ;; v >= 1 in lowercase hex, no leading zeros
  (func $hex (param $pos i32) (param $v i32) (result i32)
    (local $end i32)
    (local.set $end (i32.add (local.get $pos) (i32.shr_u (i32.sub (i32.const 35) (i32.clz (local.get $v))) (i32.const 2))))
    (local.set $pos (local.get $end))
    (loop $d
      (local.set $pos (i32.sub (local.get $pos) (i32.const 1)))
      (i32.store8 (local.get $pos) (i32.load8_u offset=256 (i32.and (local.get $v) (i32.const 15))))
      (local.set $v (i32.shr_u (local.get $v) (i32.const 4)))
      (br_if $d (local.get $v)))
    (local.get $end))

;; A text row: at least 1024 UTF-16 units and no lone surrogate (ED A0..BF). Under 1024 bytes it is under 1024 units,
  ;; and from 3072 bytes on it is at least 1024 units, so the units are counted only in between. 16 bytes at a time: a
  ;; block without ED holds no lone surrogate, and its units are its bytes that do not continue a sequence (as i8, not
  ;; below -64) plus one more for each 4-byte lead (F0 and up). A block with an ED is looked at byte by byte.
  (func $textrow (param $src i32) (param $len i32) (result i32)
    (local $i i32) (local $c i32) (local $units i32) (local $count i32) (local $v v128) (local $j i32)
    (if (i32.lt_u (local.get $len) (i32.const 1024)) (then (return (i32.const 0))))
    (local.set $count (i32.lt_u (local.get $len) (i32.const 3072)))
    (block $blocks
      (loop $b16
        (br_if $blocks (i32.gt_u (i32.add (local.get $i) (i32.const 16)) (local.get $len)))
        (local.set $v (v128.load (i32.add (local.get $src) (local.get $i))))
        (if (v128.any_true (i8x16.eq (local.get $v) (v128.const i32x4 0xedededed 0xedededed 0xedededed 0xedededed)))
          (then
            (local.set $j (local.get $i))
            (loop $ed
              (if (i32.eq (i32.load8_u (i32.add (local.get $src) (local.get $j))) (i32.const 0xed))
                (then
                  (if (i32.lt_u (i32.add (local.get $j) (i32.const 1)) (local.get $len))
                    (then
                      (if (i32.ge_u (i32.load8_u offset=1 (i32.add (local.get $src) (local.get $j))) (i32.const 0xa0))
                        (then (return (i32.const 0))))))))
              (local.set $j (i32.add (local.get $j) (i32.const 1)))
              (br_if $ed (i32.lt_u (local.get $j) (i32.add (local.get $i) (i32.const 16)))))))
        (if (local.get $count)
          (then
            (local.set $units
              (i32.add (local.get $units)
                (i32.add
                  (i32.sub (i32.const 16)
                           (i32.popcnt (i8x16.bitmask (i8x16.lt_s (local.get $v) (v128.const i32x4 0xc0c0c0c0 0xc0c0c0c0 0xc0c0c0c0 0xc0c0c0c0)))))
                  (i32.popcnt (i8x16.bitmask (i8x16.ge_u (local.get $v) (v128.const i32x4 0xf0f0f0f0 0xf0f0f0f0 0xf0f0f0f0 0xf0f0f0f0)))))))))
        (local.set $i (i32.add (local.get $i) (i32.const 16)))
        (br $b16)))
    (block $end
      (loop $b
        (br_if $end (i32.ge_u (local.get $i) (local.get $len)))
        (local.set $c (i32.load8_u (i32.add (local.get $src) (local.get $i))))
        (if (i32.eq (local.get $c) (i32.const 0xed))
          (then
            (if (i32.lt_u (i32.add (local.get $i) (i32.const 1)) (local.get $len))
              (then
                (if (i32.ge_u (i32.load8_u offset=1 (i32.add (local.get $src) (local.get $i))) (i32.const 0xa0))
                  (then (return (i32.const 0))))))))
        (local.set $units (i32.add (local.get $units)
                            (i32.add (i32.ne (i32.and (local.get $c) (i32.const 0xc0)) (i32.const 0x80))
                                     (i32.ge_u (local.get $c) (i32.const 0xf0)))))
        (local.set $i (i32.add (local.get $i) (i32.const 1)))
        (br $b)))
    (i32.or (i32.eqz (local.get $count)) (i32.ge_u (local.get $units) (i32.const 1024))))

  ;; JSON.stringify's quoting of WTF-8 bytes, with `$` after the opening quote when $dollar is 1. While 16 bytes are
  ;; left, they are stored as a block, and the output moves past those that need no escape (all 16, or up to the first
  ;; that does: below 0x20, ", \, or ED); the room was made for 6 per byte, so the block's extra bytes are overwritten.
  (func $quote (param $pos i32) (param $src i32) (param $len i32) (param $dollar i32) (result i32)
    (local $end i32) (local $c i32) (local $e i32) (local $cp i32) (local $v v128) (local $m i32)
    (i32.store16 (local.get $pos) (i32.const 0x2422))
    (local.set $pos (i32.add (i32.add (local.get $pos) (i32.const 1)) (local.get $dollar)))
    (local.set $end (i32.add (local.get $src) (local.get $len)))
    (block $done
      (loop $b
        (if (i32.ge_s (i32.sub (local.get $end) (local.get $src)) (i32.const 16))
          (then
            (local.set $v (v128.load (local.get $src)))
            (v128.store (local.get $pos) (local.get $v))
            (local.set $m (i8x16.bitmask
                            (v128.or
                              (v128.or (i8x16.lt_u (local.get $v) (v128.const i32x4 0x20202020 0x20202020 0x20202020 0x20202020))
                                       (i8x16.eq (local.get $v) (v128.const i32x4 0x22222222 0x22222222 0x22222222 0x22222222)))
                              (v128.or (i8x16.eq (local.get $v) (v128.const i32x4 0x5c5c5c5c 0x5c5c5c5c 0x5c5c5c5c 0x5c5c5c5c))
                                       (i8x16.eq (local.get $v) (v128.const i32x4 0xedededed 0xedededed 0xedededed 0xedededed))))))
            (if (i32.eqz (local.get $m))
              (then
                (local.set $pos (i32.add (local.get $pos) (i32.const 16)))
                (local.set $src (i32.add (local.get $src) (i32.const 16)))
                (br $b)))
            (local.set $m (i32.ctz (local.get $m)))
            (local.set $pos (i32.add (local.get $pos) (local.get $m)))
            (local.set $src (i32.add (local.get $src) (local.get $m)))))
        (br_if $done (i32.ge_u (local.get $src) (local.get $end)))
        (local.set $c (i32.load8_u (local.get $src)))
        (local.set $e (select (i32.load8_u offset=384 (local.get $c)) (i32.const 0) (i32.lt_u (local.get $c) (i32.const 128))))
        (if (i32.and (i32.eqz (local.get $e)) (i32.ne (local.get $c) (i32.const 0xed)))
          (then
            (i32.store8 (local.get $pos) (local.get $c))
            (local.set $pos (i32.add (local.get $pos) (i32.const 1)))
            (local.set $src (i32.add (local.get $src) (i32.const 1)))
            (br $b)))
        (if (local.get $e)
          (then
            (if (i32.eq (local.get $e) (i32.const 117))
              (then
                (i32.store (local.get $pos) (i32.const 0x3030755c))
                (i32.store8 offset=4 (local.get $pos) (i32.load8_u offset=256 (i32.shr_u (local.get $c) (i32.const 4))))
                (i32.store8 offset=5 (local.get $pos) (i32.load8_u offset=256 (i32.and (local.get $c) (i32.const 15))))
                (local.set $pos (i32.add (local.get $pos) (i32.const 6))))
              (else
                (i32.store16 (local.get $pos) (i32.or (i32.const 92) (i32.shl (local.get $e) (i32.const 8))))
                (local.set $pos (i32.add (local.get $pos) (i32.const 2)))))
            (local.set $src (i32.add (local.get $src) (i32.const 1)))
            (br $b)))
        ;; 0xED: a lone surrogate (ED A0..BF xx) is \udxxx; ED 80..9F xx is an ordinary code point, copied
        (if (i32.ge_u (i32.load8_u offset=1 (local.get $src)) (i32.const 0xa0))
          (then
            (local.set $cp (i32.or (i32.shl (i32.and (i32.load8_u offset=1 (local.get $src)) (i32.const 0x3f)) (i32.const 6))
                                   (i32.and (i32.load8_u offset=2 (local.get $src)) (i32.const 0x3f))))
            (i32.store (local.get $pos) (i32.const 0x64755c))
            (i32.store8 offset=3 (local.get $pos) (i32.load8_u offset=256 (i32.shr_u (local.get $cp) (i32.const 8))))
            (i32.store8 offset=4 (local.get $pos) (i32.load8_u offset=256 (i32.and (i32.shr_u (local.get $cp) (i32.const 4)) (i32.const 15))))
            (i32.store8 offset=5 (local.get $pos) (i32.load8_u offset=256 (i32.and (local.get $cp) (i32.const 15))))
            (local.set $pos (i32.add (local.get $pos) (i32.const 6))))
          (else
            (i32.store8 (local.get $pos) (i32.const 0xed))
            (i32.store16 offset=1 (local.get $pos) (i32.load16_u offset=1 (local.get $src)))
            (local.set $pos (i32.add (local.get $pos) (i32.const 3)))))
        (local.set $src (i32.add (local.get $src) (i32.const 3)))
        (br $b)))
    (i32.store8 (local.get $pos) (i32.const 34))
    (i32.add (local.get $pos) (i32.const 1)))

  ;; ---------------------------------------------------------------------------------------------- numbers
;; The decimal digits of v (below 10^17), written backwards so that they end at $end; returns where they start. Two
  ;; digits per step from the DIG table; the divisions by 100 are multiplications (x * 0x51eb851f >> 37 = x / 100 for
  ;; every 32-bit x), and one 64-bit division splits off the low eight digits when v needs more than eight.
  (func $utoa (param $v i64) (param $end i32) (result i32)
    (local $x i32) (local $q i32) (local $j i32) (local $hi i64)
    (if (i64.ge_u (local.get $v) (i64.const 100000000))
      (then
        (local.set $hi (i64.div_u (local.get $v) (i64.const 100000000)))
        (local.set $x (i32.wrap_i64 (i64.sub (local.get $v) (i64.mul (local.get $hi) (i64.const 100000000)))))
        (local.set $j (i32.const 4))
        (loop $eight
          (local.set $q (i32.wrap_i64 (i64.shr_u (i64.mul (i64.extend_i32_u (local.get $x)) (i64.const 0x51eb851f)) (i64.const 37))))
          (local.set $end (i32.sub (local.get $end) (i32.const 2)))
          (i32.store16 (local.get $end)
            (i32.load16_u (i32.shl (i32.sub (local.get $x) (i32.mul (local.get $q) (i32.const 100))) (i32.const 1))))
          (local.set $x (local.get $q))
          (local.set $j (i32.sub (local.get $j) (i32.const 1)))
          (br_if $eight (local.get $j)))
        (local.set $x (i32.wrap_i64 (local.get $hi))))
      (else (local.set $x (i32.wrap_i64 (local.get $v)))))
    (block $two
      (loop $pairs
        (br_if $two (i32.lt_u (local.get $x) (i32.const 100)))
        (local.set $q (i32.wrap_i64 (i64.shr_u (i64.mul (i64.extend_i32_u (local.get $x)) (i64.const 0x51eb851f)) (i64.const 37))))
        (local.set $end (i32.sub (local.get $end) (i32.const 2)))
        (i32.store16 (local.get $end)
          (i32.load16_u (i32.shl (i32.sub (local.get $x) (i32.mul (local.get $q) (i32.const 100))) (i32.const 1))))
        (local.set $x (local.get $q))
        (br $pairs)))
    (if (i32.ge_u (local.get $x) (i32.const 10))
      (then
        (local.set $end (i32.sub (local.get $end) (i32.const 2)))
        (i32.store16 (local.get $end) (i32.load16_u (i32.shl (local.get $x) (i32.const 1)))))
      (else
        (local.set $end (i32.sub (local.get $end) (i32.const 1)))
        (i32.store8 (local.get $end) (i32.add (local.get $x) (i32.const 48)))))
    (local.get $end))

  ;; The high 64 bits of the 128-bit product a * b.
  (func $umulh (param $a i64) (param $b i64) (result i64)
    (local $a0 i64) (local $a1 i64) (local $b0 i64) (local $b1 i64) (local $p01 i64) (local $p10 i64)
    (local.set $a0 (i64.and (local.get $a) (i64.const 0xffffffff)))
    (local.set $a1 (i64.shr_u (local.get $a) (i64.const 32)))
    (local.set $b0 (i64.and (local.get $b) (i64.const 0xffffffff)))
    (local.set $b1 (i64.shr_u (local.get $b) (i64.const 32)))
    (local.set $p01 (i64.mul (local.get $a0) (local.get $b1)))
    (local.set $p10 (i64.mul (local.get $a1) (local.get $b0)))
    (i64.add
      (i64.add (i64.mul (local.get $a1) (local.get $b1))
               (i64.add (i64.shr_u (local.get $p01) (i64.const 32)) (i64.shr_u (local.get $p10) (i64.const 32))))
      (i64.shr_u
        (i64.add (i64.shr_u (i64.mul (local.get $a0) (local.get $b0)) (i64.const 32))
                 (i64.add (i64.and (local.get $p01) (i64.const 0xffffffff)) (i64.and (local.get $p10) (i64.const 0xffffffff))))
        (i64.const 32))))

  ;; Schubfach's rop: the 64 x 126-bit product g * cp, shifted to 64 bits and rounded to odd.
  (func $rop (param $g1 i64) (param $g0 i64) (param $cp i64) (result i64)
    (local $z i64)
    (local.set $z (i64.add (i64.shr_u (i64.mul (local.get $g1) (local.get $cp)) (i64.const 1))
                           (call $umulh (local.get $g0) (local.get $cp))))
    (i64.or (i64.add (call $umulh (local.get $g1) (local.get $cp)) (i64.shr_u (local.get $z) (i64.const 63)))
            (i64.shr_u (i64.add (i64.and (local.get $z) (i64.const 0x7fffffffffffffff)) (i64.const 0x7fffffffffffffff))
                       (i64.const 63))))

  ;; The text of one number: React's four specials, +0 as 0, else Number::toString (ECMA-262 step 5, NOTE 2).
  (func $num (param $pos i32) (param $bits i64) (result i32)
    (local $abs i64) (local $c i64) (local $q i32) (local $k i32) (local $h i32) (local $t i32) (local $g1 i64) (local $g0 i64)
    (local $cb i64) (local $cbl i64) (local $vb i64) (local $vbl i64) (local $vbr i64) (local $s i64) (local $out i64)
    (local $up i32) (local $wp i32) (local $st i32) (local $len i32) (local $n i32) (local $x f64)
    (local.set $abs (i64.and (local.get $bits) (i64.const 0x7fffffffffffffff)))
    (if (i64.ge_u (local.get $abs) (i64.const 0x7ff0000000000000))
      (then
        (if (i64.ne (local.get $abs) (i64.const 0x7ff0000000000000))
          (then (return (call $lit (local.get $pos) (i32.const 313) (i32.const 6)))))
        (if (i64.lt_s (local.get $bits) (i64.const 0))
          (then (return (call $lit (local.get $pos) (i32.const 330) (i32.const 12)))))
        (return (call $lit (local.get $pos) (i32.const 319) (i32.const 11)))))
    (if (i64.eqz (local.get $abs))
      (then
        (if (i64.lt_s (local.get $bits) (i64.const 0))
          (then (return (call $lit (local.get $pos) (i32.const 342) (i32.const 5)))))
        (i32.store8 (local.get $pos) (i32.const 48))
        (return (i32.add (local.get $pos) (i32.const 1)))))
    (if (i64.lt_s (local.get $bits) (i64.const 0))
      (then
        (i32.store8 (local.get $pos) (i32.const 45))
        (local.set $pos (i32.add (local.get $pos) (i32.const 1)))))
    ;; an integer below 2^53 is its own shortest text
    (local.set $x (f64.reinterpret_i64 (local.get $abs)))
    (if (i32.and (f64.lt (local.get $x) (f64.const 9007199254740992)) (f64.eq (f64.trunc (local.get $x)) (local.get $x)))
      (then
        (local.set $st (call $utoa (i64.trunc_f64_u (local.get $x)) (i32.const 11808)))
        (return (call $lit (local.get $pos) (local.get $st) (i32.sub (i32.const 11808) (local.get $st))))))
    ;; Schubfach: x = c 2^q
    (local.set $q (i32.wrap_i64 (i64.shr_u (local.get $abs) (i64.const 52))))
    (local.set $c (i64.and (local.get $abs) (i64.const 0xfffffffffffff)))
    (if (local.get $q)
      (then
        (local.set $c (i64.or (local.get $c) (i64.const 0x10000000000000)))
        (local.set $q (i32.sub (local.get $q) (i32.const 1075))))
      (else (local.set $q (i32.const -1074))))
    (local.set $out (i64.and (local.get $c) (i64.const 1)))
    (local.set $cb (i64.shl (local.get $c) (i64.const 2)))
    (if (i32.or (i64.ne (local.get $c) (i64.const 0x10000000000000)) (i32.eq (local.get $q) (i32.const -1074)))
      (then
        (local.set $cbl (i64.sub (local.get $cb) (i64.const 2)))
        (local.set $k (i32.wrap_i64 (i64.shr_s (i64.mul (i64.extend_i32_s (local.get $q)) (i64.const 661971961083)) (i64.const 41)))))
      (else
        (local.set $cbl (i64.sub (local.get $cb) (i64.const 1)))
        (local.set $k (i32.wrap_i64 (i64.shr_s (i64.sub (i64.mul (i64.extend_i32_s (local.get $q)) (i64.const 661971961083))
                                                         (i64.const 274743187321))
                                                (i64.const 41))))))
    (local.set $h (i32.add (i32.add (local.get $q) (i32.const 2))
                           (i32.wrap_i64 (i64.shr_s (i64.mul (i64.extend_i32_s (i32.sub (i32.const 0) (local.get $k))) (i64.const 913124641741))
                                                    (i64.const 38)))))
    (local.set $t (i32.add (i32.const 1024) (i32.shl (i32.add (local.get $k) (i32.const 324)) (i32.const 4))))
    (local.set $g1 (i64.load (local.get $t)))
    (local.set $g0 (i64.load offset=8 (local.get $t)))
    (local.set $vb (call $rop (local.get $g1) (local.get $g0) (i64.shl (local.get $cb) (i64.extend_i32_u (local.get $h)))))
    (local.set $vbl (call $rop (local.get $g1) (local.get $g0) (i64.shl (local.get $cbl) (i64.extend_i32_u (local.get $h)))))
    (local.set $vbr (call $rop (local.get $g1) (local.get $g0)
                      (i64.shl (i64.add (local.get $cb) (i64.const 2)) (i64.extend_i32_u (local.get $h)))))
    (local.set $s (i64.shr_u (local.get $vb) (i64.const 2)))
    (block $have
      ;; one digit fewer: a multiple of ten (ECMA-262 wants it from two digits on; the JDK from three)
      (if (i64.ge_u (local.get $s) (i64.const 10))
        (then
          (local.set $cb (i64.mul (i64.shr_u (call $umulh (local.get $s) (i64.const 0xcccccccccccccccd)) (i64.const 3)) (i64.const 10)))
          (local.set $up (i64.le_u (i64.add (local.get $vbl) (local.get $out)) (i64.shl (local.get $cb) (i64.const 2))))
          (local.set $wp (i64.le_u (i64.add (i64.shl (i64.add (local.get $cb) (i64.const 10)) (i64.const 2)) (local.get $out))
                                   (local.get $vbr)))
          (if (i32.ne (local.get $up) (local.get $wp))
            (then
              (local.set $s (select (local.get $cb) (i64.add (local.get $cb) (i64.const 10)) (local.get $up)))
              (br $have)))))
      (local.set $up (i64.le_u (i64.add (local.get $vbl) (local.get $out)) (i64.shl (local.get $s) (i64.const 2))))
      (local.set $wp (i64.le_u (i64.add (i64.shl (i64.add (local.get $s) (i64.const 1)) (i64.const 2)) (local.get $out))
                               (local.get $vbr)))
      (if (i32.ne (local.get $up) (local.get $wp))
        (then
          (local.set $s (select (local.get $s) (i64.add (local.get $s) (i64.const 1)) (local.get $up)))
          (br $have)))
      ;; both or neither inside: the closer one, the even one on a tie
      (local.set $cbl (i64.sub (local.get $vb) (i64.shl (i64.add (i64.shl (local.get $s) (i64.const 1)) (i64.const 1)) (i64.const 1))))
      (if (i32.eqz (i32.or (i64.lt_s (local.get $cbl) (i64.const 0))
                           (i32.and (i64.eqz (local.get $cbl)) (i64.eqz (i64.and (local.get $s) (i64.const 1))))))
        (then (local.set $s (i64.add (local.get $s) (i64.const 1))))))
    ;; x = s 10^k; with len digits, n = k + len is the position of the decimal point
    (local.set $st (call $utoa (local.get $s) (i32.const 11808)))
    ;; s may end in zeros: drop them from the text, each one a power of ten more in k
    (local.set $len (i32.sub (i32.const 11808) (local.get $st)))
    (block $bare
      (loop $tz
        (br_if $bare (i32.ne (i32.load8_u (i32.add (local.get $st) (i32.sub (local.get $len) (i32.const 1)))) (i32.const 48)))
        (local.set $len (i32.sub (local.get $len) (i32.const 1)))
        (local.set $k (i32.add (local.get $k) (i32.const 1)))
        (br $tz)))
    (local.set $n (i32.add (local.get $k) (local.get $len)))
    (if (i32.and (i32.le_s (local.get $len) (local.get $n)) (i32.le_s (local.get $n) (i32.const 21)))
      (then
        (local.set $pos (call $lit (local.get $pos) (local.get $st) (local.get $len)))
        (memory.fill (local.get $pos) (i32.const 48) (local.get $k))
        (return (i32.add (local.get $pos) (local.get $k)))))
    (if (i32.and (i32.gt_s (local.get $n) (i32.const 0)) (i32.le_s (local.get $n) (i32.const 21)))
      (then
        (local.set $pos (call $lit (local.get $pos) (local.get $st) (local.get $n)))
        (i32.store8 (local.get $pos) (i32.const 46))
        (return (call $lit (i32.add (local.get $pos) (i32.const 1)) (i32.add (local.get $st) (local.get $n))
                  (i32.sub (local.get $len) (local.get $n))))))
    (if (i32.and (i32.gt_s (local.get $n) (i32.const -6)) (i32.le_s (local.get $n) (i32.const 0)))
      (then
        (i32.store16 (local.get $pos) (i32.const 0x2e30))
        (local.set $pos (i32.add (local.get $pos) (i32.const 2)))
        (memory.fill (local.get $pos) (i32.const 48) (i32.sub (i32.const 0) (local.get $n)))
        (return (call $lit (i32.sub (local.get $pos) (local.get $n)) (local.get $st) (local.get $len)))))
    (i32.store8 (local.get $pos) (i32.load8_u (local.get $st)))
    (local.set $pos (i32.add (local.get $pos) (i32.const 1)))
    (if (i32.gt_u (local.get $len) (i32.const 1))
      (then
        (i32.store8 (local.get $pos) (i32.const 46))
        (local.set $pos (call $lit (i32.add (local.get $pos) (i32.const 1)) (i32.add (local.get $st) (i32.const 1))
                          (i32.sub (local.get $len) (i32.const 1))))))
    (i32.store8 (local.get $pos) (i32.const 101))
    (local.set $n (i32.sub (local.get $n) (i32.const 1)))
    (i32.store8 offset=1 (local.get $pos) (select (i32.const 45) (i32.const 43) (i32.lt_s (local.get $n) (i32.const 0))))
    (local.set $st (call $utoa (i64.extend_i32_u (select (i32.sub (i32.const 0) (local.get $n)) (local.get $n)
                                                         (i32.lt_s (local.get $n) (i32.const 0))))
                     (i32.const 11808)))
    (call $lit (i32.add (local.get $pos) (i32.const 2)) (local.get $st) (i32.sub (i32.const 11808) (local.get $st))))

  ;; tables:begin (ref/wasm/tables.py writes these lines; do not edit by hand)
  (data (i32.const 0)
    "00010203040506070809101112131415"
    "16171819202122232425262728293031"
    "32333435363738394041424344454647"
    "48495051525354555657585960616263"
    "64656667686970717273747576777879"
    "80818283848586878889909192939495"
    "96979899")
  (data (i32.const 256)
    "0123456789abcdef")
  (data (i32.const 288)
    "nulltruefalse\22$undefined\22\22$NaN\22\22"
    "$Infinity\22\22$-Infinity\22\22$-0\22")
  (data (i32.const 384)
    "uuuuuuuubtnufruuuuuuuuuuuuuuuuuu"
    "\00\00\22\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00"
    "\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\5c\00\00\00"
    "\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00\00")
  (data (i32.const 1024)
    "\d4\8dqZ\c9\ed\0cO\b5\d1\a0\9a\b0\e8\01[!\16\1c\f7\0e\16{~\ee\b5g\f7\80\a7\9c\11"
    "\b4\11\b0\c5\d8D/e\f2\f7R,g\ec\16\0e)\0e\c07z\9d\f2P\f5_B\f0\b8V\12X"
    "\baqf\f9\94\17\c2@\91\195\c0`E\a8y\f7\b5p\f5\87\f2\9cg\81\c2!\cd\9a\08\dau"
    "\f9\f7&\919\f5\e3R\01\02\1b\a4Hm\aeD\94\f9\eb@a\f7OB\cd4\af\e9\06\f1\f16"
    " \5cF\ce\ce\8b\19j{T\18\a9\a4\81\e9WM\e3\d1q\a5<\e1T\c9v\13T\1d\ce\ba,"
    "\a4\82A\8e\b7c\e7Cn\c5BC\e4\a4\c8#:\04\9c\e3Xl\a5l\b0\08\9ek\a0\d4\0d\06"
    "\fb\9cI\e9\13\bd\eaVYm~\bc\e6vq\1e\c8\b0\07!C\97\88E\e1\bd\fe\c9\eb+\c1~"
    "\a7\e7\a5\01\05\f2@o5\96\97\a9\df\df\01~\b9\1f\eb\9a\9d\c1\00Y\f7DyT\19\b34K"
    "\c7\7f\22\af\17\ce3G\93\9d\fa\a9z\c2\c3Ur\cc\d0\b1\f2|\ecq\ea\c8]v\f7\03\06V"
    "\8e\a3@\8e(\97#[U:~+\f9\cf\04x?\e9f\0b\baE\e9H\11\95\feU\c7\0c7\13"
    "\feA>\12\90o\a8t\1b\88\ca\bc\0b\ae\f1Q\feg\cbAs\8cS]\af9\d5c\09X\c1t"
    "e\86o\01)=\a9J\f3\fa\10\83\07\e0\cdC<\0aL\02\a8.uw\1e+\1b8?3\16\06"
    "\96n\d6\01 \f2\90_\b1U\af\f9\98\c2\118\de\be\deg\e6\f4sL(\de%.G5\0e`"
    "d11\a6p!Sz?0\d6I\d8\eeI3\83'\f4\84\c0\1a\dca3\c0\11;\e0\8b\a1B"
    "i\ec\5cj\00\afIN\f5\cc\a7\95\e6o\b4\1b\a8\e0\c7C\9a\b1B}U\ae?\bc=\e6S,"
    " \1a\d3\cf\e1Z5d\aa\be\ff\fc\caQv#\b3\e1\a8\0c\1b\af*P\88\98\cc0oA\f85"
    "\c2\e7S=\af%\22@m\e0\d6\f3X4`^7\d9\1fb\18\09\9df{\cdW\b9\f4\863J"
    "\92z\19\e8y:\17R\96\d7\df-*\9f\8fn\db.\e1\ec\c7.\acA\ab\df\7f\f1T\7f\0cr"
    "\c6\175\ae\0c~\13iE\cc\ff\1b\bb\cb\e0\1c8F\f7$\0a\98\0fT\9e\d6\ff\af\95<\1a\17"
    "`k_\ea\d4\ac?C\18\123\f3\aac{\12\99xe\dd\87\14\99k&P\ebQ\de\05_j"
    "\14\fa\1d\b1l\10\14VRs\ef\a7~\d1\18U\dd\94\b1\8d\f0\d9\dcD\a8\c2\f2\1f2Az*"
    "\fb\ba\b5\e2\80).n?\04\1e3Ph\90]//^\b5\00\ee$X\996K\8f\a6\86sd"
    "Y\bf\b1*\9a\f1\83F{\f8\08\d9\1e\d2\c26(2\e9\dd)\1c\d3p]Z\0e(\fe\1c\9eW"
    "\ed\f4 K\ee|BZ~{\0b \98}~,\f1\c3\80\a2\be05H2\c9\a2\19\e0\ca\fe\09"
    "N\06\ce\d0\fdM\88s\b6\0e\9e\c2\99D1C\0b\05\d8s1\0bm\5c\91\d8\e4\ceG\9dZO"
    "\a2\9dy)\c1\d5\f0IA\adPr9\e4\aer\d1\95\c2\a8\ce\22NvhH\b4\83\f59~7"
    "A\de\ceS\a5\e8\a4^\87\d3)6\91a\cb\12\00\e5\0bC\84 \b7K\05v!\f8@\81ou"
    "gny\9e\d3\00%y<#\cfY\ce\ce\18o\b9\be\fa\b1\0fg\ea`\fd\e8\d8G\d8\0bG?"
    "\94\98\c8\f4rR\88M\ca G\06\ad<\9f2\ed\c0\0d\ee\b7P\0d|C\01\a5\a3\e1-e7"
    "$gq\be,\da=c64\b7O\81\f1P,\83R\f41\8a\aedO+\90\92\0c\01\8e\0d="
    "k\ea\86\e9\a9}\07\7fE\80\ea\e04\e3H{\89\bb8!\bb\97\9fe\9df\88M*\1c\07I"
    "\a1/\fa\80byLQ\e4\1em\a4\ee|\d2 MY\fb3\b5\fa\09A\1d\7f\8a\83X\ca\0eg"
    "\16\c2+S\88\f7\0fhb\cb\10lZ\ddJ\0b\ab\01#\dc9\f9?SN<\da\bc\aeJ\a2\22"
    "\ef\9a\b5I.\94\99B\d8\c9\e1c%\a2N5\18+\bcB}S\8fjZ\a9\cf\9f\08\9dJU"
    "F\ef\fc\ce\fdu?U\ae\ba?\e6\06\e4nw8\8c\fd\0b\cb\c42D%b\99\1e\9f\e9\8b_"
    "\f4ybF\ab\07\1em\08\9d(d\cbuy2\90a\e8\d1U9KWmJ\ed\1c\09+a("
    "\0dN \dbw\c7\d5E$\d5\bd\b0m\22\b4\06{\16\9a^Yr\bco\06U\c9\1aIjS$"
    "\fc\11H\e5\ad\8ecY\05D\d4{:\88\0f\1d\96A\d3\1d\8b\d8\82G\04\d0\a9\fca\d3rJ"
    "\8a\02R\c9\11\f4jr\d3L\a9\fa\cf\eb\eaC;5\dbmA\c3\88[\a9p\87\c8\0c#\efO"
    "\96*|\f1\cd5:I\ee&9m=O\bf\0c\89\aa\c6\e8\af\ef)u|q[Hb\182a"
    "\07\22\d2S&&\bb]\fd\8d\af\06\b5F[glN\db\0f\85\1e\fcJd>Y\05\c4k\afR"
    "GJ\c5\7fn\ca\f9wm\fd\c1;\d3\12\7f7\9fn7fX\08\fb_\bd\ca4\96BB\ffE"
    "\b2\8b_\eby\d3\c8L\cb;*xh\9b2kQ\aceE\f6\eb\dazw,\ddY\da+\84+"
    "\a7VQ\04\c5\bcHb\f9\89J\ae\ae\bci<REt\03\04\97\a0N\94\a1;X%\ca\87c"
    "\1e\a2S\d2l\be\cd}\edh_\c0;\10\a6\05~N\a9\0eW\98\a4d\8a\ed\e5\99\fc\0c\b87"
    "\98\0b!r\12\ad\83P\08\be\84\e1\96=\93,y<\e7\f4AWi@\07\98\d0\1a\df\caup"
    "\5c\faq!\03\f2\0eg\a4Y\e7*\98D\89M\b0.[\b45[rRP\e1\85U\13j\07>"
    "&\f2H\90\c4\15\f5A\0d\81\d1\aaB\bb\d2d>P\0e\1a\d4\22\88i\15h\82D\04\92\b7\07"
    "\cb\d9q\ae\a9\e8lTDSh\d0i\0e\c6\1f<\ae\f4\f1\baS\8aC\9dB \0d\bb>k\19"
    "-}\87\e9\f7\85\10l\94j\00\15\f8\fd\11\0f\bd\fd\05\ee_\9esVCU\00D\931\dbX"
    "\97d\9e\f1\7fK)E\9c\aaf6\dcZ\af`\8c:\ca\b5\ccx\a8n\c7\dd=\8a\93\c4K4"
    "\d6.\08+\0a\c7\86X\d2\17\cb\a1\0fj\09]\12\bf9\ef\d48\d2Fuy\a2\b4?\bb:\17"
    "\1d\98\8fK\eeZPq\88\f5\03!\99+\91\0b\e4\ac?\09%\af\a6Z\d3*\03\b4\ad\ef@\09"
    "P\8a\ccm\eaX\85H\a9\88\02\90$&g\07L\dd\e0\e2C\8e\08t\0eA7\b3m\a3>r"
    "p\17\e7\1b\03\a5\d3\5c\a5\cd\c5\f5\8aOe[\f3E\1f\e3h\eaBJ\eb\0ak\91\d5r\b7b"
    "\86\0928\0ew\d1v\ddw\de\1b\bc\b7X\04k\d4\f4,\d8\f8\0d_\18\93K\160\c6\13\1d"
    "\ef\a9\90\bdy-\0bL\13\dc\a2\de\8c\9e\dc0\7f\a9\1a\fc\f5{\abyQ\93\041\ae\fd`\01"
    "\ff\ed\ae\c9\c4\fcUa\0e\a9\03\f4$\fe\b3\1ae\beX\a1\d0c\deM\a5\ed\02\90\1d\98)b"
    "\a20\c1\9b\1a\06\97|\a1\e27\b3\95&\dci\e8&4\16\e2\04\acc\1b\82\f9(\de\1e\b0T"
    " \1f\90\de\b4\d0\bcO\e24a\ba\b1\18\c0Cg\cb\19d!\81\94\7f\9dTh]\1c\c1\99\1f"
    "R<\ae\e9Mg\10f~\10\ed}\e3\00{LB0X!\0b\b9\a6Qe@W\fe\b5\00\fc\09"
    "\ceY\13\81\a2-RA\1d\cdE\98\91\000;\e3\c2\eb47|\83h\95\aeo\c0\b5\cdLx"
    "\b6h\89]_c\9cSwXY\00+>\0a-+\ba:\b1\b2\82\e3B\93\13\e1\99U\cb\a1="
    "x\c3*\b5\ea\9d\05k\1e\ec4\f6\88x\9cb-iU\f7\ee\17\9eU\b1\89]+\07\faI5"
    "\f1 \11\f9\8by~D\c1\07~\ef8\fb\07\11\b54\e8\f4\df(\97mh\0c0\7f\c1^\a6\01"
    "]]S*\b3 \acW\ed\09\c0e4\b2\1eN\b1J\dc!\5cM#F$;3\1e][\e5$"
    "\b5\aa\93\9c\c6{8p\06\c5\1e\fd\94\f8n!*\22v\b0k\c9\c6Ylj\e50w`\f2M"
    "\88N+\8d\bc:\d2G\f0!QZ_\80[>@\17\12\15\94\f7\e9r\7fi\1b*2\9a\c5c"
    "g\dft\aa\a9_\ee[\cc\ba\e2T[{\04\03\ec\e5\c3\ee\ba\7f\8bI=b\b5\10I\fci\02"
    "\ac<\06~\91\ff\abu\fbiU\b4A-Cj\8a08\cb\da2#^\fc\87w\c3gW\cf!"
    "\a1\f3,<\e2[OK\cal,i\b9\12\d9g\cf\85\e1\f9i\f9~xv\14G\a8(Q[Y"
    "?\9e\e7\c7T\94e`\f8\a9\05\ed\86\da\15a\cc\b1\1f\d3C\10\1eM\93!\9e\bd8\15\abM"
    "\adO\ccQ9Mc{R\cf\c9\95'U\abb\8b\0c=\0ea\d7\b5bu?n\11\86\aa\22\02"
    "\d5\d60\d8\80\df\f7N*\99\be\da\04\22\82N\bcW\81\f3\9aeY~\10\f50\91\d4\9c6\17"
    "\c9\df\cd\c2HQ\14e@\f7\f3@\dd\e3^_n\19\0b\cf\d3\0d\ddP\cd\c5\5c\9aJ\b6\18\19"
    "\bez\a2\a5\dc\d7\b0@>\9e\b0\ae;\f8FG\97\f7\03\09aY\81g/\fd\80\17\f9Y>%"
    "\12\c6\9cm\1a\e1\cdR&d\9a\df`\ae\feP\db\04\17\be\aeM>B\85\b6\ae\7fMXeZ"
    "\f9:\8b\96\17I\fdi;W\e4e\e2&\a2\10\94\95\a2\ab\df\a0\caT\95\12\1d\eb\81\85N\0d"
    "C\11\82\bc\7fM\d5C\11B\17\bc4\d1>$\d2N\03\94\ff{\88l\826%`T\e8\ca\06"
    "t\a5\02\10f\96\d3V\9b+\84\e6\a9\86\d5k\f7\1d\02@\eb\11vE\16V\03R\ee\9ew\09"
    "\f1/\d0\cc\deO#o\ef\bck\b6\e3\97\f2[\8eYs=\b2\0c\e9X\f3c\89+\b6\ac[\16"
    ">\e1\f5\fd\f4\d6 G\c2\1c\a1\ef\c4#\16E\ca\ce\ef/\bb$\ceq\03.h\7f\a1\9fV;"
    "\d5\0b\f3\bf\95P\0b[\03XS\cc\1a\e6\de\15w\09\5cf\11\da\d5H\cf\acBp\15\b8\18+"
    "\8bu\c6\a3\e8\5c\89t\18\aej\80U\f3\8d^o\c4\9e\1c\ba\b0:]z\be\bbfD\5c>e"
    "Y\d0K}.Z\95Ja\98\fc\1e\9d\16e7\c2\b3\df.\17]Uw\cf\f3`\fe\94\8an%"
    "\01\c3\7f%\ac}w_?\f6\b3\feC\d5\bej\01\9c\cc\ea\bc\97_L\99^\f6\fe\cf\dd\cb;"
    "h\c6\adwa\8c2z[\97\f0\97\19\96\ac_\86k\f1\92\e7\09\c2a\af\12ZF\e1D\bd\7f"
    "k\bcZB\b9\d44N\bf\db\14\05\81\9d\ca\7fF\fa]\9d[T!}\ff\c5\87n\ce\c8\dd2"
    "\9e.K\e4\e2\a9\1ad2k9%\a5\a0\e4[~Xo\83\b5T\15P\5c\ef-\84\ea\e6\b6|"
    "2\ad\f25\91\10\11@\e3%\8b6UR\920PH\84\89\1b\b4\81f\04\a3\de\f0!\ea\b6M"
    "s\d3i\d4\e2\5c\01Rj\82\18'\1b\88\c5W\8f\0f\bbv\b5\b0\9aA\ef\01zR\af9\d1_"
    "\7f\b2\91W\22\81\f7hJ6\c3P\e5\f5\81L\99[Ay\1b4\f9S\08\c55\da\1d+\9b#"
    "\e1\e2\cd-I\c3-Cmj\91\ae\e4\88\e2\02\01kII\a8k|k\ae\10O\17\a1tjQ"
    "4\efm\07\ed\22\fdU%\da\d8E\e7\f6!A]\bf$9W\82\caD\eb\14G\9eR\92\81\1a"
    ".2\a1\8e\8b\d0\10n\dd\87>\fdP\1d\9c]\f2\f4\80\d8\a2s\0dX\e4\9f\cb\fds\17\b0\17"
    "\8e]\9a\13O)qF\84\19\d6\97)y&FJ/*\ec\e4\0e\b5p\9f\f5\bc\bfu[\0a="
    ";\8c\ee\bcPr*Z\7f\c40f\91\afnJ\c9\09\f2c\0d\f5!H\cc6Z\eb\0d&\f2!"
    "\0ev\b6l\15\88isz$]E\16p\83i\0b\f8\91\f0\ddlT\5cbP\17\d1\11\c0\02n"
    "o\c6t\c0\e4#\ddIN@\ac\0d\db\cc\9bq\7f=!g\d4\9f.v\b03\ad\e2\c4G\f9h"
    "\ff\fd\80R\10\b3\8b^'\f6\f0Nj9\94m\991g\a8\a6\f5\a2K\b9\91\8d\a5\ee-\10>"
    "\c2\b5>\da=\bc\04y'\e9Ho\17\e3\190\9b\c4\cb\e1\97\96\d0`\ec \07Y\ac\b5\14@"
    "\af\03\a3\b4\ac\absMW\1alz#^\ddL\b2\d2\04!\e1E\ec{\8a\90F*\9f\96\c8G"
    "\8e\a8\d0\80\1ak#co@\05U\7fx\a0l?\ed\a6\00\e2\88OO\bff7w\ff\f9\19\0a"
    "1\15\0b\01\d0\a7\e5~\fe=\f2\f1\cb\5c\f6\5c\8e\aa\d5\00@\86\84e2\cb\c1\f4o}+\17"
    "\a4\bbw\cd\cc\d16Q(<\ce\c3\8c\97\efx\b7/\c6\0a\d7\a7\f8@ 0\d8\cf\a3\df\f2\13"
    "\8b\7f\a3w\be?\f4g\99\e6Y\19\06\99\849\a2\ff\b5_\98\cc)SH\85\e1\ad\d1\e06a"
    "O\99\91L\e0\d6\87Bm7\81\f1\da\b3\f8\00K\f5\e8\e0f\f1rjG\f2\01\1c+\86'\1b"
    "o\f7S\1a\1f\c1(U\06\f5g\16\bc\d1R/Y,CH\7f\9a D8\f7\1fEcAB\0c"
    "\f4F8\0d2\f7\00m&%3\08\d2\9b\03z\c38`\d7\f4\f83W\85\ea(\a0A\166{"
    "6\faL\ac\90-\c3E\9e\bb \804x^/\f0){\e0M\af\9eo\fc\f8\cd\99\edY\caK"
    "\f3\87b\80q\bfKY\96-\0b{${;V\f6\9f\1b\cdZ\ccoG\acWobP/\c9\11"
    "\bd\cc\c5\e1*zLr\12Y\e5\03\e7~\db\02\97p\d1\e7\bbap[\dc\e0\1d\03\ec\cb\e2\1b"
    "\ac\f3\0dS\96\b4&I\16\e7\17\9c\89\09O\16\13\b9|\1e\8a\ba\0au\f0\a4\8c\c6uBK="
    "\0f\940\e5\d4.\a2]&\b7\a3k\91\9b\a2Jrv\c0\1dw%\e8J\85\92\1cVt|\e8n"
    "Q\8a\cdb\8b\d5\d9w\08\84\fa\bcS\fas1t;q\b5\a2w\e1_\a0i\c80v\fb\8f'"
    "\90/\f4]\b5_\b4L\b3\87\d3\f3\c4b\a6\1f\80\b2\86\c9\bb2\baz\1f\d9\b8\1f;\d1\a32"
    "\cd\8e8\a1\fc\8e.b\e6\e0\93L/t\e9\0e=r`\e7\96\a5\8bN\1e\e7\0f\0aY\c3\baX"
    "/\1dg\a5$<\ac}\c9q\19\10(\d2*A&\e4\b8\ea\b6\c9\89d;\8eGs\86\0e\ef\00"
    "\eb\1c\c7\bb\f8:nP\c9ql\8fk\d8X\1a\bc\b0\05c-/X@n\c1V\0cV\e0\13\15"
    "\93\e7\d5\04\af~\f3f\e2\9bW\ad\89\00S;\a9\1f\ab\d0Xe\5cRO\16F$n\00\dc\15"
    "\ed\b2U\0dG\84\e3A?x\9e\b6\f1\99I^\15\ebU\15\d8\06lie\c00$\e9\8fB}"
    "\de\88\11\11\e0kVT\843Z\83\ba\0c\021~mt\daLVxCi\5c{\cf.\0ahZ"
    "\fd{\ed\c3G\bd\f3kB\fa^\b2\17\dd\0cw\cb\fc\bd\9cl\97\5cV\02\95\e5\c1\df\b0p\12"
    "\d5c\fe\16\8a\df\16E\ce\10\1e\9bLZ\8d[\89l\fdWC\ff\8an\b0\e7\fc\c4\ad\c3{\12"
    "\d4VdF\9c2oX\f3R\ca\d0Wi\c9\0evEP8\b0[\bfF)\0f\d5sy\87\07?"
    "\8a\d5\e6&M,2quK\bb\1f\8f\a5\a51nDRR\d7\89\8eZ\91o/\e6\d8\ea\eaZ"
    "%\9d\0eu\df\07rHt\8c\bfQzU\22/\a2.\e4T2\a6\e9s\86\ade\1c*\ef6\18"
    "\1b\f2\1cw[\eb\ba\5c\d2\8a\84\e3T\bf\f8,|\8e}\92\af\22/J\db;\9dO\aa2\fa#"
    "\93}b\ea\18\d1\b1v\f8\92\fb\18\aa\ea)Svd\e8!G\a7\f4^\c6\a8/G\bb\bbT\0f"
    "+\1d\ed\e78\ec\f6Kl\ed\f28\fcb\dd%E\c8\e1?\8e\13\8by\df{Q\8e\93\d1\fb\22"
    "j\d3\e7\ff\a4\0f<a\7f\c9\daq\dc\da/O\bbB\86\99\1d\a6\c9M\cc:\e2'}\15\f3X"
    "\c5jp\c2\95\d6u|\ad\f7i\d9a\22\b8tkU\c0\cewx\91c\be_\ee\ad\b4N\93\10"
    "\22\11\cd\0b\93\93\a7Oe\19%\8b\90\d8u@\04\b5\e1\12\b8\85r\7fn\f5\d4\11\b4\8d\bc\00"
    "\9c]\81u\c67\f5e%\91\dd\a7)>\fdf\e3J4\91k\f9\90Q\84\daJ\86T\cb\fdk"
    "O\a2\f6@\89\c7@AjH\a2\9eC<\feo\b2\03\f1g\a8\a5gh\dcs\d0\fd8-\fd\7f"
    "(6'S \1e\86SJ\f6\d9\97-$df \f8\b8u\b3\b1\d1B\d5\91\e1\df\8a\b6\e9Q"
    "4\c0\f4UR\1c\e9j!\b65f\11$\a9\1c)\00\f7w\dbI\87U\81^\91\1eA\83\bac"
    "\87f\92\f9\15;lD\01\b2\da~\9a\02bi\a6=\ea(#\f8ym\01P\c4\97]7\03\0f"
    "\eb\ca!\87\82\c6\94W\01@\d0\dfJ,\9c%\22o\81\d2\ce\9e\10F\01\00\0d\b3\08\bdIQ"
    "7\18\cfP\b1\97\1ap\01\00H\eb\0d\c8B5\c5yr\0d\c1\df\aeY\01\00\a0\22\0b\a0hw"
    "7.\f5=g\19\bfG\01\00\80\e8\08\80 y\8c\e3!c\d8[\cbr\01\00\00tA3g["
    "\d6\82\81\82\13\e3\d5[\01\00\00\90g\8fR|\df\9bgh\dc\e8wI\01\00\00@\b9r\a8\16"
    "\fe\92r\0d\c7\a7\8cu\01\00\00\00\c2\easW\98u(q\d2\1f\0a^\01\00\00\00hU\f6E"
    "z\c4\86Z\a8L;K\01\00\00\00 \11\c5\04\90m\a4]\0d\e1^x\01\00\00\00\00\b5\a1\07"
    "\d9\8a\83\e4=\e7K`\01\00\00\00\00\c4\e7R\ae\086\1d\cb\85\09M\01\00\00\00\00\d0\1f\0f"
    "\e3\0d\f0a\aboB{\01\00\00\00\00\80\cc1\82q&\1b\89\8c\9bb\01\00\00\00\00\00\0a["
    "\ceZ\b8\15\d4\d6\e2N\01\00\00\00\00\00\08|K\91\c0\22 \be7~\01\00\00\00\00\00@\13"
    "o\a73\82\e6d\f9d\01\00\00\00\00\00\00)\f2\85\5c\9b\eb\83\c7P\01\00\00\00\00\00\00T"
    "\c2\04J|\bc\9c\9f@\01\00\00\00\00\00\00\10\9d\07\10\fa\93\c7eg\01\00\00\00\00\00\00\00"
    "\e4\d2\0c\c8\dc\d2\b7R\01\00\00\00\00\00\00\00PB\0a\a0\b0\a8,B\01\00\00\00\00\00\00\00"
    "\80\d0vf\e7\0d\e1i\01\00\00\00\00\00\00\00\00\da+\85\1f\0b\b4T\01\00\00\00\00\00\00\00"
    "\00HV7\19<\c3C\01\00\00\00\00\00\00\00\00@\bd\8b[\93kl\01\00\00\00\00\00\00\00"
    "\00\001\d6\e2u\bcV\01\00\00\00\00\00\00\00\00\00\f4D\82\91cE\01\00\00\00\00\00\00\00"
    "\00\00 ;\9d\b5\05o\01\00\00\00\00\00\00\00\00\00\80b\17^\d1X\01\00\00\00\00\00\00\00"
    "\00\00\00\82\df\e4\0dG\01\00\00\00\00\00\00\00\00\00\00\d0\98\d4\afq\01\00\00\00\00\00\00\00"
    "\00\00\00@z\10\f3Z\01\00\00\00\00\00\00\00\00\00\00\00\95s\c2H\01\00\00\00\00\00\00\00"
    "\00\00\00\00\88Rjt\01\00\00\00\00\00\00\00\00\00\00\00\a0\db!]\01\00\00\00\00\00\00\00"
    "\00\00\00\00\80|\81J\01\00\00\00\00\00\00\00\00\00\00\00\00\945w\01\00\00\00\00\00\00\00"
    "\00\00\00\00\00\10^_\01\00\00\00\00\00\00\00\00\00\00\00\00@KL\01\00\00\00\00\00\00\00"
    "\00\00\00\00\00\00\12z\01\00\00\00\00\00\00\00\00\00\00\00\00\00\a8a\01\00\00\00\00\00\00\00"
    "\00\00\00\00\00\00 N\01\00\00\00\00\00\00\00\00\00\00\00\00\00\00}\01\00\00\00\00\00\00\00"
    "\00\00\00\00\00\00\00d\01\00\00\00\00\00\00\00\00\00\00\00\00\00\00P\01\00\00\00\00\00\00\00"
    "\00\00\00\00\00\00\00@\01\00\00\00\00\00\00\00ffffffff43333333"
    "\85\ebQ\b8\1e\85\ebQ)\5c\8f\c2\f5(\5c\0f\9d\ef\a7\c6K7\89A\bbI\0c\02+\87\16Y"
    "\95\b2\0cq\ac\8b\dbh+\a9\13\d0D\d8\f0t\11\c2\a3\8d#\d6\e2SU\87\dc\0c7\e0\f3C"
    "\da4\b6\d7\82\de\1bCDl\b0p\92\e6\8fi^!\bd\f2j\ca_k\d4F\1a\81\1d\a4L\0f"
    "~\e70\c2\88;\e6U\10\9f\ae\cdJ\83p?\cbRZ\9b\a0/\b8D\0dL%>\a2\02ZL"
    "\df\ea\f6^g\7f\f3mG\13\a2\96\03\d1\5c-\7fU\92\e5\85\ff\f5W\d3uNEi\da\e3="
    "eD\a8\b7\04f^Fu\91\0b\d1\ed\e1O~\09\07\da%\a1\09\97p\ef\1b\ac\81|i\19J"
    "\07l\ae\84\1an\12Z&\e3\bcg0!\e1TlVX\9d{\be\0eH\85\82\fdR\c0M\e7C"
    "\ad\f0&b_\caJsmjb\1e\9a\af\0bS$ZR\1b\19\d5;\5c\f1!\b5~\ae\bfoB"
    "\83\ae\0eIGw\c9I\f4\e7\90\98\8b\cc\bfN\d2\b0J\db>%\0fv\ba\0c\1b\f4xz\ccJ"
    "u\8d\08I2\84r^b=\af)\c7.=\22\f7=m:(\d0\8eK\81\97\f2\ba\05\bf\fd4"
    "X\96{]@\80\e4x\cfX\b7\c4\a21\c9T\13E\c9J\00\cd\b6`\a5\e0\c5\03O\c1m]"
    "\a9\9d:\a2f\0a_MQM\9e\9c\a5\9a$1\a8b\f7i\d7C\cb{\82H\fd`o\f7\a0N"
    "\edN,\bb\12\03\09ch\a0\ca\80\bf\92M%$?\f0\c8\dbh:O M\d53\99\a8\d7\1d"
    "\06e\80A\f9\da\c3~\00\15\22\86[\a7\f2b\9f\1d\cd\9a\fa{ie\cd\10\e8\04\16\b9[\02"
    "\18~\0a\af\fb/!Q\a4@Sj\de`Ihz\fe\a1%\96Y\e7@\b63\dc!\e5\b3: "
    "]\ca\9c\a2V\8f\d8g\bdR`i;\86\f7\19\b0n}\e8\de\a5\13Sdu\b3\babk,{"
    "Z%1\edK\1evBP\c4\c2\fbN\bcV/\c3;\e8\e1\df\96Vj\1a:\d1\92\b1\93We"
    "i\c9\b9\b4L\12\12U{.tu\f4By7\ba:.*\0au\0eD\96\8b\f6]\905\94_"
    "*\91\e3\a9v\ee\e3l\89\12$cM\ef\b9e\bb\0d\b6T\c5\be\1cW\07B\83\82\d7%\fbj"
    "cq^\dd\9d\98\b0E\06h\cf\ce\12\eb\c8\08\d1\1b\97\c8/\f4\80o\a3\d9K\b1\b7\11\dbZ"
    "\0e\e3x\a0\8c\f63Y\b5G\d6\8d,\0e|\15q\82-M=\c5\5cG\91l\ab\a4#\d8\fc]"
    "\82\9d\15\15b\08.r\1b\14\dfm\9f&.ch\e4\aa\dd\b4\06X[IC\7f\f1\e5\1eXO"
    "\86\83U\b1\908\13I;\9c2\c1\84\e5\acr\d78\efN\b4\8d\ebt*-\84\9b\07<\aej"
    "\ac`\bf\d8)>\89]UW\03\16\060XUVM\cc\13\bb1\d4J\ab\12i\de\04\c0yw"
    "\be{\e0R+\e9\b9w\11Q\dbc\a1\99\8f%\cb/MB\bc\ed\c7_\0dt\af\1c\81\14\a67"
    "\d5\bf=hc\f1\9fL\0b\90\bf\e3\00\aaQy\ef2\c9\a68\82\99z\ab\19\cc\d2gvOu"
    "&\8f:R-h\14b\22\ae\09\0fS\f8\a5*\1e\0cb\db\bd\b9vN\1bX\a1\a5u\93QU"
    "\97F\03_\c9\c2\8a}\c5Y5<\bc\b8\b5;E\05i\b2:\02od\9e\14\91\96\96`\91|"
    "k7\87[\95\ceXP\b2C\a7\ab\ab\b3\da\16\88_\9f\af\aa\0bG@\f5\02\b9\ef\22\f6\aex"
    "\db\98\98\b2\aa\12\d8fT\9e\c1\b2\04\bd\e4\0d\15G\ad[UuFRvK\01\8f\d00\eaW"
    "D\9f\8a|w\f7\d1A,\09\01\0c\da\f3TF\072D\c7X\f2Oi\ac\0ehF\c3\1f\bb#"
    "\d2\f4\9c\d2\13\f5?T\8a\d8\ec\d15\e6\c8Ou]Ju\a9]fC;\ad\f0\a7\c4Q:&"
    "\bb\c8CUB\fc\d6k\c4\ae\1as\07\b6\c3Vbmiw\9b\96EV\d0\8bH\8f\9f\91\9cx"
    "\b5\8a\87_|x\04E@\d6\06\d9\b2\a7\e3F\22\11\0c\cc\93\8dmn\9a#>[Q\0c9>"
    "\1bt\d6<v\a4WX\15\b61|\a7\d6`K\af)E\ca\91\83\acFD+\8e\96\1f\12\e7U"
    "\19\a9n\10\b6\05\14qmx\e3\f0\98\b6q\09\14T%\0d\f8jvZ\bd\c6\82\8d\ad+\8e\07"
    "\dc\dc\1d\a4\f9\bb^H1\d2\9b\d7\8a\bcqlaa\c99\5c\c6\cas\82\83,\8cD\c7\82-"
    "\e7M\d4\c7I8\a2\5c\9b\cfV\a3\039\02>\85qC\06;`\1bJI\d9\ab\82\9c-h~"
    "\09\1c\9f\a3\913\92v\db\8e\acj\faH@J\07\b0\e5\82t\5c\db^Ir\f0\eea:\00U"
    "\d2\8c\845]\b0\e2K\07\f5Y\f2\e7a3wQ\e1\a0U\c8\b3jyq\ee\8fP\a6\9c\b8>"
    "\0d\81M\11m)\22a[X\a6s\eb\16\fa~>g\a4\da\f0\ed\b4M\afF\b8\8f\ef\aba2"
    "\ca>:\c4\e7\afT|K\a4\f3\e5\18\13i\1d\a1\98.\d0\1f\f3vco\83\5c\1eG\0fTd"
    "\1bzXs\19\5c\92O\f35}K\9frv\03^\c3\c0\eb[\93P\7f\eb\efa\122\84\bd8"
    "\e55\9a\bc|\0f\dae\ef\bf\b4\0e(\d0\ca\13\1d+H\fd\96?{Q\bf\cc\c3\0b @\a2\5c"
    "\17\bc9d\12f/A3\0a\03\a3\19\00\b5cY\93\8f\d3\83\d6Kh\ea\a9\d1\04)\00\88\1f"
    "G\dcr\dc\cf\deoSU\ee\da\03T3\d32\d2I\c2\16s\e5\bfBw\8b\15\03\10)\dc["
    "Q\a9\03\beQ\a2\ccjX\12\bc\d1L\db\f9\12@Ti\fe\da\81pUG\a8\c9\a7p\af\94u"
    "\cd\a9\ba\fe{\01ZD\06\ed:\86\c0\f2vD\e2B\c4\ca,\cf\5cm<{\91\a3\cd\eaW:"
    "\815\d0;\8ar}W\fd\c8\da\82\a4\88y{\9b\f7\0cc;\f5\fdE\97m\15\cf\b6\d3\fa\15"
    "^\bf\148\92\bb\fco\be\15\ef\e4\8a\1f^V\b22\aa\f9t\fc\96Y\ff\aa%\b7\08\e6\e4\11"
    "[\f5Ta*\fd\abG\cc\88\84\92\a0Q\ea'^U\ee\ceC\c8\acrFA\07\84\9a\82\10s"
    "\e5\dd\f1\0b\03m\bd[\d2\cd\05\d0\ae\9bsB\b7\e4'\a35WdI\a8\a4\04@\f2\e2\c2N"
    "\f2m\d9\d1UXmu\0c\a1:3\1dk\d1J\f5W\14\dbw\13\f1]\a3M\95\c2}\22A\22"
    "*\13\ddH\c6B'K\1c>D5\fe\81\9aND\b8aA=\d1>x\94\96\d3\ee\c9\9c]\17"
    "\9c\c6\e7\cd\fd@2`vx\dc\8b\a1\b0\17y\17\d2\1f\0b\cb\00\f5L\92\93\e3o\b4\f3\12\14"
    "\be\e92x\de\9a!{\b6\85\d2\7f\ed\85QS\98T\c2\f9\b1H\81b\c57u\99W\9e\a7B"
    "\e0v\9b\94\c1\d3\cdN\04\93*\e1\12\e5R53\be\f8 \9c\1f\16~9\eb\105\1e\08\ebn"
    ")\98`\1a\b0\7f\ded.\bc@\f7\e4l\22?T\13\1a\15\c0\ff\b1P\be\c93,\b7\f0\812"
    "C\dc\14D3f\8e@\98\d4\8fV_\8d\01B\9f\93T\d3\1e=Jg\8d\ba\7f\8a\98H\cf\1c"
    "\7f\dcv\0f\7f\ca\a1R\0bb\99;\ad\d3\a50e\b0\f8\a5e\08\1bBoN\14\96\8a\dc\b7s"
    "<\1a\c1<<\da\c4i\b1\b0S#D\c7\bfR\96\ae\cdcc{\9dT\f4&vO\039fu"
    "E%>\b6\82/\b1C]R+\d95\c7QD\a2;0\bdj\b2Nl.\ea\de\c1\efq\1c:"
    "N\c9Y\97\88[\a5V\f2T\b24&[\b0ar\07{\df\06\16QE[\aa\8e\90\1e|\f3\1a"
    "Pr^2>#\e8n\f8v\17\b4\fd,\1f+\d9\c1~[\cb\b5\b9X-_\ac)\fe#Lo"
    "G\ce\cb\e2\d5\f7\faF\f1\18\bd\87\feO\a3rs\b0\dfj\89\8c\91q\1b[\fb\a5\fd\7f8\04"
    "\5c\c0\7fU\d4\d6\daZ\af\15\c9\84df`\03\b0f\99wC\12\afH\8cD\077\1d\85\b3\02"
    "\b3\0a\8f\f2kPKtF\07r\be.\08\ec\1d\f5nr(#\0d\09]\059[\98X\d3\bcd"
    "\f7\8b[ \1c\a4mJ8\c7\15\ad\13\a90j\bf\ac\c53`\d3\15w\8c\0bV{\1f\a8\1a]"
    "2\8a\04\c3\19\a9D_\09\d6D\fc\e5\ec\ae}[;\9d5\ae\ed6L\08x\9d\96Q\8a%~"
    "\93\f8a\efI|\f1y?\f3\fb\f0\e8v\a2\16\dc\c6\b4\f2\07\fd\8da\99\c2\fc\f3S\92\1b\12"
    "\16\9f\90(\d30\0bN\14\02\97)C\a8\afA\bd1\b4\0d\85\b4\de|\ed\9c\f1\a8\9es\7fO"
    "d\c1)>7]\e5c\f1\e3Z\baK)\99?\e9\cd\87\fe\f8\b0\eaO\8d\e9{\fb\a2\ba\ad\7f"
    "\0f\e3r\ca\f4\e7\dd\7f\15\dc_\92\d1]|\7f\d9\e8[\08\f7\1fKf\abI\e6AA~cL"
    "z\ed\af\06,\b3\d5Q\ef:\b844\98Opb$\f3\9e\89\c2wA\bf\c8\f9\f6\5c\13\a6&"
    "\d0\d3Q\fe\a8\9d\bfh2A)\8ba\85\d6=s\a9t\cb ~\ccS\c2\cd\ed\08N\04\12K"
    "\c2\ba\c3\a2\80\fe\09C\ce\d7W:\0b\9dAo\d1*9\d1\cd0Ck\b0\bf\bf\c3\de\94\022"
    "\a7\88\fa@>Z\cfUZ\99\cc\cfK\aa\9bA\b9\d3.g\cb\e1\a5D\e1\ad\a3\0c\a3\ee\e2\1a"
    "\c1R\b1>\126\d6m\cf\af\d2\ad\d1}\d1wgu'2\a8\91\deW?&B\be\a7dty"
    "\b9*\b9\c1\b9\a7KF\ff\84\ce1\86P\90G\5cD(i\5c\0cyp\cc\d4\b0Op\1a\1a\0c"
    "I\d0\b9\edIp\faY\d6CZ\d9YH{Vnsa\f1\07\8d\fbG\ab\9c\aez\e19\fc\11"
    "}\855\82\d9\14,sE\94J\c4h)-\03\fd\9d\f74\e1C#\5c\d1\a9;\d0STWO"
    "\ca\e4\92]\e7\cf\b5I\0e\bb/@vC\acr\ab\07\eb\c8\0b\b3\efuI+\19\cdV\d2F\04"
    "\ef\d2\88m\09\5cY^:\bc\ad=\12u\05\1d\f2\db\d3\8a\07\b0zK/0\be\97\0e\c4jJ"
    "P\c6\1f\de\d8L\c4x\b1\e6\c9\f2\b09\11wsk\19\18G\0a\9d`\c1\eb\07\8f\8d\94\dax"
    "\5c\bczF\9fnJM4V\06\0c>\dd\ae`\94`\c4p\98J\aa{ \bd\a3y\96\fbJ4"
    "\dd\e6i\8d\13\a2\eeb\80\caOax\fc;\10\17\1f\bb\0avN%O\00\a2\0c\81\93c\96&"
    "%\98^D#\17\a2~\99iG\9b\85\d2#$\1d\e0~\03\e9xNeH!9|\04B\b6i"
    "\17\80e\9c\ed\93\0bQ\a0\1a\94\96\03h+n\df\cc\eaI\f1\0f\d6@M\15\10\126S\bcq"
    "f\e1\aa\dcN\e6\bcg\ae\bb\19P#\85`\1c\84\e7\bb\e3\0b\85\fdR%\96\14@\1c\04\1a}"
    "\9d\1fc\e9ojdB\1dx\10\00}6{J\9528B\e6C:j\c8Y\1a\00\c8\f0\91]"
    "\de\8e\c6\01\85i\fbT\d4GH3\d3\f3\a7\17\e4\0b\d2gjT\fcCv9\a0\c2u)Sy"
    ";F\83\0cw\ed\c6lV\c2f7\89u\eb\0e/8\9c\a3\c5\8a\05W\125R,\d4*\89%"
    "\bf\f9|\1c\9e\08\9eEB\f7t#\10\ef\a07\98\8fa\fa\fc@co6%\bb8\80~\01Y"
    "F\d9\1a\95\fd3\1cY\91\ea\c8\93f\98gz\9fz\15D1\c3IG\a8\bb\a0\dc\1e\ad\1f\15"
    "e\f7\bb9\b5\9e\0fr\a5\92g\c7\97\ae2\08\84_\96\94*\b2?[Qu\ec\05\13\f2\8e\06"
    "\03\e6\11\aa\bb\c1\ffHt\f7\89\d1\a8\c1\d8\1ek\d6OC,i\cctS\f2\0f\1c\0ei\f4J"
    "\89\ab\0ci#Tp]C(s\16\d8 ]\22\07V=\87OC\c0JiS\8f\abyM\175"
    "rV\95\0bL\05\9aw\0e\1f\b2E\5c\e2\be![xw<\a3j\ae_\d8\18(\9e\16\b5\984"
    "\e2\f9\c5\96\82\88\8bL\13GSKE\f7F]\9d\5c\d6\8aj\daxzR\0bRE\d5\be\a4{"
    "~\b0\de;UH\faa\a8\a2A\04\11\ff\b6/1\8d\18cw\d3aN\edN\01\9d\0d\cc\f8r"
    "\b6\ae\8d\9eXRi}\e1\17\02\c8\15\e0Z\1e\f8\be\d7~\e0ATd\b4\ac\01\a0D\b3H\18"
    "\f9\cb\df\cb\e6gCP*\8a4\b3\03):`\fbo\19\a3\b8\ec5@\ee\d4\f6(6\87.\00"
    "+\b3(8\f4\ad\bcf\e3\87$\db\89\0b\e4\19\bc\f5\86\c6)\8b0R\839\1d|\a1o\b6\14"
    "0^\d2\9eTo\c0A\9c\c7}\96\e7\f2\91\10\b3\96P1T\e53i_?\c9\f0\d8\b7\1c4"
    "\f5\de\a6ZC\84)T\80\ff\a0\c0\e0_}v^\b2\b8{\cfiTCf\cc\80\00\e7\7f\97+"
    "c\1d\c1\92\e5B\bak\a3\e0\9a\cd\a4\ccX_\1c\b1\cd\db\ea\9b.V\b6\b3Hq\1d\0aGL"
    "\b0\8d\a4|U\16\f2D\92\5cm'\b1\a1\05=\b3\e2\a0\fa\bb#Pn\e9`\15?\e85<{"
    "\f6N\1ab\96\1c@X\ed\b3\aaeS^c/^r{Nx\b0\99FX\f6\ee\eauK\1cY"
    "\fd\b6\f8\e3&\e7\f5p&\8a\b1DV\12\fat1_-\83\85R^Z\eb\d4Z\9d\deA\fbC"
    "'L$\9c7uKH\89\dd{\17\b24\fcOr\13:`\bf\ee\abstb\f9\8b\b6\ba\c6L"
    "\c2B\fbL\cc\8b\89\5c\90\1ba\d6^\958\0a\9bh/\d7\09\a3\07J\a7\afMx\e5\dd\c6!"
    "^\a7\18%v\9erv\0b\19I\8d\d5/>i\18\b9\13\84^\18\c2^\d5\e0\a0\0a\de\bf1T"
    "\ad-v6\e5y\ceK\11\e7\b3;Kf\c1)\e2\15\bd\f0\a1\5cJy\e8\a4\ec\c5\de\d6\9b\0f"
    "\1b\ab\fd&\1bJ\08a\baP\bd\04\7fE\16&|\22\fe\ebH;\a0M\c8s\97\d0\987x\1e"
    "`jcF\0e\923|\d9R\f2\80\f4X\c00M\88O8\d8t\5ccGB(g\90\adf\0d"
    "p\d3r\93F*}Ol\9b\86R@\f1\1eq\81\85\84\85\0a\aa.\7f\14_\d7P\cdN\fe4"
    "4\d16\d1n\ee\beeC\7f\dfs\d7\0be*\f6@\92\da\8b\8beQ\9c2\19\c3\12\a3\1dU"
    "+g\db\ae<\09\1eA\17\c2\ad5BO\b1]E\d8+~\c7\0e0h\8a6I\bc6\e5N|"
    "7\e0\efdl\a5YS\08\92:0\92\ea\0b}\93\e6\bfP\f0\1d\aeB\a0A\95&\a8\bb<\17"
    "\ebp\99\e7\e6/\b0j\9a\02\22\a4\a6\92\c7>\bc\c0z\ec\eb\bfYU\e1\ce\b4\e9\1eB92"
    "\96\00/\bd\bc\ccGD\81\a5\90T\b2\01a[$4K\c8\fa\ad?mh\a2\1aT\1di\ce+"
    "\b6)<\a0\c8$fW\87\1b\e2\dc}\ba>V^!0\80\a0P\ebE9I\1b\17\cb.2x"
    "d5\803g\e7\deo'u\f8$x\e4\e9Y\83\f7\cc\c2\85\1f\7fY\86*-\b7\f9\e9\87a"
    "i,\d7\9b\04\e6\98G\05\22$,.\bbl4Bz\8b,\d4<\8er\07\d09\e0I\f8\ad "
    "\9b.\09\8av\fd\a4[\9f\d9\c7\19;`\be3\af\8b:;\c5\caPI\b3G\06{b\b3\feB"
    "\e5E\f7\91;\11Nu\b8rp^j\85\97QQ\9e\92A\c9\0d\d8]\c6[\c0~\bbj\ac'"
    "\da\b1\db\9a:>\13K8\16\cd\cbbU\f0R\c4O,^\f7\c9\1ex\f3\89\ae\dfjUM\1e"
    "\9c\0c\bd\b1\92\a1\18`\c3\d4\be\7fUD\a4~}p\ca'B\81\e0L\9c\10\ff2\11\9d\b6K"
    "\95M\aa?\d0\ce\00{\93\1a\98Q\e8\94\8a_\11>\88\cc\d9\0bgbuH\13\0e\edC\d52"
    "\dad\d3\d6G\d6\b8N+m\0f\d8\f0\cf\dd[\91\d4\eb\8a\0c\8a\f4}\ab\ae\18\c0\e7\7f\fc\12"
    "\a7CV\a2\a3\a1\c3d\89X\ad\99\ec\ff\c9(\b9\cf\11\b5O\81\9cP\a1\13\f1z\f0\ff\07\07"
    "\c7?\0e\c4?4}@\e7B'/\8d\999\1fq\cc\16\a0\ff\b9.g\a4\04rKH\8f\c2~"
    "[pE\b3\ff\c7\8bR\1dj\8eo\d3\a5\9b\18H\c0j\8f\ccl\09B\b1!\a5\bfB\1e\16z"
    "A\cd\aa\18\14\ae\a8i\81\cf\a12\d1\96VC\01qU\ad\a9\f1\86T\cer\81(tEE\1c"
    "4'\11\f1\ba'\9fC\a5(\01\ba)\d1\9d\16 \a5N\1b+\d91l\a1\da\01\90\0f\b5/$"
    "\b3\1dr\afUG\8eV\b4{\01@\d9\90\8c6)~\8e\bfw\9f>E]\c9\9a\99z\0d\0a\12"
    "\0e\fd\e3\98\bf\98\canau\c4\f5\90\15\10P\a5\fdOz\cc\13\a2X\e8]\d0\f7sDs&"
    "\1d\fe?\c8\d6\0f\e8F\b9\e4\d9_\f6i\8fk\fc\fc\ff\d9\8aLsq\5c\d4\8f\cc#C\b2E"
    "\96\fd\ffG\a2\a3\c2Z\e3\a9\0c\0a\83\02\f5j\df\ca\ccl\1b\b6\9bH\e9\87pn\02\02\c4\08"
    "d\11\aeG\92V,t\db?\e7\e3\03\d0lt\83\a7\f1\d2AE\f0\5c\153\ecO6s\bdv"
    "\9c\1f\8eu\01\d1YJ\ab\f5\bc\0c\c5\f5\fd^\c7e\e3\885\1b\f6v\ab\22\fb\ad\a1\ef/K"
    "\06\eb\b5\a0\f7H+_U\b5\95\f1\1a&\f3\08k\22+\1a\c6\a0\22L\ab*\deZ\e2\84\c2 "
    "Ej\ab\f6<\01\d1yDD0^\9d\d4\d0\1aj\bb\22\92\fd\00ta\d0i\f3\e4}\10\a7H"
    "\bbb\b5A1g\f6M\0d\bb\c2P\fe\d9\b8S\927\22i\e8q\bd|H+\d1\1a\ca\5c\c1R"
    "\0e\c6\81\ba\86\c1\cac\06\89\da{n}gu\d8\04\9b\fb\9eg\d5Ol:\15cXd\ec]"
    "'n^_\fe\d8\bb\7f\df\c3\ee\04':zI")
  ;; tables:end
)
