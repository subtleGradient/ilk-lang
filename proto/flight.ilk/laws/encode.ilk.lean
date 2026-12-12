-- status: UNRATIFIED
/-! # The laws of `flight:encode` (draft, 2026-12-11)

The encoder: an arena in, React's rows out. Sources, rank 1: `ReactFlightServer.js` at bd1b10d8 (`retryTask`,
`renderModelDestructive`, `emitModelRowForWire`, `pushModelChunk`, `emitTextChunk`, `queueAtomicPair`,
`flushCompletedChunks`), the client's row parser (`ReactFlightClient.js` `processBinaryChunk`), and conform's runs of
React's own encoder on the same arenas. The definitions are in `_flight.ilk.lean`. -/

open IlkLean.Linux Flight

/-! ## Shapes, for the cell -/

/-- Functional law: for a well-formed arena the bytes written are `encode a`. HOOK (task-flight-a64, task-flight-wasm):
`a` is the arena in memory, `out` the output buffer's bytes after the run. -/
def Functional (a out : Bytes) : Prop := WellFormed a → out = encode a

/-- Streaming: a resumable encoder handed an output buffer of `P` bytes at a time writes the pieces of `encode a`,
each `P` bytes but the last, so it never holds the whole output. HOOK: `ps` are the buffers it filled, in order. -/
def StreamLaw (P : Nat) (a : Bytes) (ps : List Bytes) : Prop := WellFormed a → 0 < P → ps = pieces P (encode a)

/-- Safety, the part the definitions can say: the encoder reads only the arena's bytes (every read in `encode` is at an
index below `a.length` for a well-formed arena) and writes at most `bound a` bytes. The machine-level statements
(reads and writes stay in the arena and the buffer, termination) are HOOKs for the cells' proofs. Wanted for every
`a`; tested (conform), not proved. -/
def SizeBound (a : Bytes) : Prop := WellFormed a → (encode a).length ≤ bound a

/-- The pieces of any bytes join back to them. Closed law. -/
def pieces_join : Prop := ∀ (P : Nat) (bs : Bytes), 0 < P → (pieces P bs).flatten = bs

/-- `encode` reads nothing past a well-formed arena: bytes after it change nothing. Wanted for every `a` and `rest`;
not proved. -/
def ReadsInside (a rest : Bytes) : Prop := WellFormed a → encode (a ++ rest) = encode a

/-! ## Worked examples: React's bytes for small arenas -/

def ex_encode : Prop :=
  -- null
  encode ([70, 76, 84, 49, 1] ++ List.replicate 27 0 : Bytes)
    = ascii "0:null\n" ∧
  -- an empty array
  encode ([70, 76, 84, 49, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] : Bytes)
    = ascii "0:[]\n" ∧
  -- an object with every scalar
  encode ([70, 76, 84, 49, 14, 0, 0, 0, 7, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 240, 63, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1] ++ List.replicate 31 0 ++ [7, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 128, 8, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 2, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 97, 98, 36, 120, 99, 195, 169] : Bytes)
    = ([48, 58, 123, 34, 97, 34, 58, 91, 49, 44, 116, 114, 117, 101, 44, 102, 97, 108, 115, 101, 44, 110, 117, 108, 108, 44, 34, 36, 117, 110, 100, 101, 102, 105, 110, 101, 100, 34, 93, 44, 34, 98, 34, 58, 34, 36, 36, 120, 34, 44, 34, 99, 34, 58, 34, 36, 45, 48, 34, 44, 34, 34, 58, 34, 195, 169, 34, 125, 10] : Bytes) ∧
  -- nested
  encode ([70, 76, 84, 49, 10, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 240, 63, 5, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 107, 115] : Bytes)
    = ascii "0:[[1,[2,[]]],{\"k\":{}},\"s\"]\n" ∧
  -- a key that is not escaped with $, and index keys first
  encode ([70, 76, 84, 49, 7, 0, 0, 0, 7, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 2, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 2, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 240, 63, 48, 36, 49, 36, 36, 36, 107] : Bytes)
    = ascii "0:{\"0\":\"$$\",\"1\":\"$$$\",\"$k\":1}\n" ∧
  -- a root string starting with $
  encode ([70, 76, 84, 49, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 36, 97] : Bytes)
    = ascii "0:\"$$a\"\n" ∧
  -- a text row: 1024 bytes, referenced as $1
  encode ([70, 76, 84, 49, 5, 0, 0, 0, 3, 4, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 4, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 1, 4, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 1, 0, 0, 0, 2, 4, 0, 0, 0, 0, 0, 0, 116] ++ List.replicate 1024 120 ++ [117, 121] : Bytes)
    = ([49, 58, 84, 52, 48, 48, 44] ++ List.replicate 1024 120 ++ [48, 58, 123, 34, 116, 34, 58, 34, 36, 49, 34, 44, 34, 117, 34, 58, 34, 121, 34, 125, 10] : Bytes) ∧
  -- two text rows, ids in pre-order; a $ string as a text row is not escaped
  encode ([70, 76, 84, 49, 4, 0, 0, 0, 6, 8, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 6, 4, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 36] ++ List.replicate 1023 97 ++ List.replicate 1030 98 : Bytes)
    = ([49, 58, 84, 52, 48, 48, 44, 36] ++ List.replicate 1023 97 ++ [50, 58, 84, 52, 48, 54, 44] ++ List.replicate 1030 98 ++ [48, 58, 91, 34, 36, 49, 34, 44, 91, 34, 36, 50, 34, 93, 93, 10] : Bytes)

/-- What the precondition accepts and rejects. -/
def ex_well_formed : Prop :=
  wellFormedArena ([70, 76, 84, 49, 1] ++ List.replicate 27 0 : Bytes) = true ∧
  wellFormedArena ([70, 76, 84, 49, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] : Bytes) = true ∧
  wellFormedArena ([70, 76, 84, 49, 14, 0, 0, 0, 7, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 240, 63, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1] ++ List.replicate 31 0 ++ [7, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 128, 8, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 2, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 97, 98, 36, 120, 99, 195, 169] : Bytes) = true ∧
  wellFormedArena ([70, 76, 84, 49, 10, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 240, 63, 5, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 107, 115] : Bytes) = true ∧
  wellFormedArena ([70, 76, 84, 49, 7, 0, 0, 0, 7, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 2, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 2, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 240, 63, 48, 36, 49, 36, 36, 36, 107] : Bytes) = true ∧
  wellFormedArena ([70, 76, 84, 49, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 36, 97] : Bytes) = true ∧
  wellFormedArena ([70, 76, 84, 49, 5, 0, 0, 0, 3, 4, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 4, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 1, 4, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 1, 0, 0, 0, 2, 4, 0, 0, 0, 0, 0, 0, 116] ++ List.replicate 1024 120 ++ [117, 121] : Bytes) = true ∧
  wellFormedArena ([70, 76, 84, 49, 4, 0, 0, 0, 6, 8, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 6, 4, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 36] ++ List.replicate 1023 97 ++ List.replicate 1030 98 : Bytes) = true ∧
  -- a duplicate key
  wellFormedArena ([70, 76, 84, 49, 5, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 240, 63, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 97, 98] : Bytes) = false ∧
  -- an index key after a name key
  wellFormedArena ([70, 76, 84, 49, 5, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 240, 63, 8, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 120, 48] : Bytes) = false ∧
  -- a truncated array (count says 2 nodes, 3 needed)
  wellFormedArena ([70, 76, 84, 49, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 240, 63] : Bytes) = false ∧
  -- a string that is not WTF-8
  wellFormedArena ([70, 76, 84, 49, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 97, 128] : Bytes) = false ∧
  -- a split surrogate pair (must be one 4-byte code point)
  wellFormedArena ([70, 76, 84, 49, 1, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 237, 160, 189, 237, 184, 128] : Bytes) = false ∧
  -- nonzero padding
  wellFormedArena ([70, 76, 84, 49, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] : Bytes) = false

/-- Fixed-size pieces of one output. -/
def ex_pieces : Prop :=
  pieces 3 (ascii "0:[1,2]\n") = [ascii "0:[", ascii "1,2", ascii "]\n"] ∧
  pieces 4 (ascii "0:[1,2]\n") = [ascii "0:[1", ascii ",2]\n"] ∧
  pieces 100 (ascii "0:[1,2]\n") = [ascii "0:[1,2]\n"]
