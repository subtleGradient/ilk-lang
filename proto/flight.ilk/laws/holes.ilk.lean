/- Draft, production Flight (bd1b10d8). One root containing independent
   promises and async sequences. Model bodies are inline Flight JSON from
   encode, without the row header or LF; ids are fresh lowercase hex, > 0.
   A promise occurs as "$@id", a sequence as "$id". A producer returning
   undefined closes with C; non-void iterator returns are outside this slice. -/
namespace Flight.Holes

structure Row where
  id : String
  body : String
  deriving DecidableEq

def wire (r : Row) := r.id ++ ":" ++ r.body ++ "\n"

inductive Hole where
  | promise (body : String) -- one model or E{"digest":...}
  | sequence (start : String) (items : List String) (stop : String)
    -- X iterable, x iterator, R readable; stop = C or E{"digest":...}

def bodies : Hole → List String
  | .promise b => [b]
  | .sequence s xs e => s :: (xs ++ [e])

-- Exact projections forbid missing, extra and reordered items while
-- admitting all interleavings. Starts precede the root, settlements follow.
def allowed (root : String) (holes : List (String × Hole)) (rows : List Row) : Bool :=
  let ids := holes.map Prod.fst
  let starts := holes.filterMap fun (id, h) => match h with
    | .sequence s _ _ => some (Row.mk id s)
    | _ => none
  let header := starts ++ [Row.mk "0" root]
  ids.eraseDups == ids && !(ids.contains "0") &&
  rows.take header.length == header &&
  (rows.drop header.length).all (fun r => ids.contains r.id) &&
  holes.all fun (id, h) => ((rows.filter fun r => r.id == id).map Row.body) == bodies h

/- Duplex extension, one ordered authenticated connection, each direction
   has its own names. A model is an independent Flight document plus a
   table of hole/capability paths (no reserved application keys). Call
   arguments use the inline encodeReply JSON subset. A fresh call id owns
   one result slot. Dispatch only a live handle's explicitly exported own
   method. Release removes authority for later calls, not accepted calls.
   No id reuse. Disconnect atomically revokes handles and rejects outstanding
   slots (including blocked nexts); no subsequent delivery. -/
inductive Slot where
  | pending | streaming | fulfilled | failed
  deriving DecidableEq

inductive Event where
  | model | close | error | drop

def step : Slot → Event → Option Slot
  | .pending, .model => some .fulfilled
  | .streaming, .model => some .streaming
  | .streaming, .close => some .fulfilled
  | .pending, .error | .streaming, .error => some .failed
  | .pending, .drop | .streaming, .drop => some .failed
  | _, _ => none

def dispatch (connected live ownMethod : Bool) := connected && live && ownMethod

theorem terminal (e : Event) :
    step .fulfilled e = none ∧ step .failed e = none := by cases e <;> decide

theorem revoked (connected ownMethod : Bool) : dispatch connected false ownMethod = false := by
  cases connected <;> rfl

end Flight.Holes
