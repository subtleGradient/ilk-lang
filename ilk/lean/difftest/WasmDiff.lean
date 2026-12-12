/-
The Lean half of the WebAssembly differential test (wasm/README.md). Not a proof file and not part of the library:
nothing here is trusted by a proof, and it is free to use what the subset forbids (Lean's JSON, IO). The test as a
whole is what admits an instruction.

Reads the cases gen.py writes (one module per line), decodes each function body with the model's decoder
(`decodeBody`), runs each case with the model's `invoke`, and writes, per module, the same line engines.js writes:
per case [trapped, results, window after, the bytes of every store outside the window, pages, globals]. Where an
engine writes the bytes it changed, this writes the bytes of every address the model says it stored to; compare.py
holds the two to the same memory.

    wasmdiff CASES OUT [--fuel N]
    wasmdiff --decode BODIES OUT     one body (hex) per line in, its instructions out (`showInstr`), or `none`
                                     (decode_parity.py holds it to ilk/mc/wasm.py)
    wasmdiff --script SCRIPTS OUT    one module per line with a list of calls, run in order on one instance (the state
                                     of each call is the last one's): the spec's own tests (spec.py)
-/
import Lean.Data.Json
import IlkLean.Wasm.Sem
import IlkLean.Wasm.Decode

open IlkLean.Wasm Lean

def hexDigit (c : Char) : Nat :=
  if c.isDigit then c.toNat - '0'.toNat else c.toLower.toNat - 'a'.toNat + 10

def hexBytes (s : String) : Array (BitVec 8) := Id.run do
  let cs := s.toList.toArray
  let mut out := Array.mkEmpty (cs.size / 2)
  for i in [0:cs.size / 2] do
    out := out.push (BitVec.ofNat 8 (16 * hexDigit cs[2 * i]! + hexDigit cs[2 * i + 1]!))
  return out

def toHex2 (n : Nat) : String :=
  let d := "0123456789abcdef".toList
  String.ofList [d[n / 16 % 16]!, d[n % 16]!]

def valTy : String → ValTy
  | "i32" => .i32 | "i64" => .i64 | "f32" => .f32 | "f64" => .f64 | "v128" => .v128
  | "funcref" => .funcref | _ => .externref

def parseVal (t v : String) : Val :=
  let n := v.toNat!
  match t with
  | "i32" => .i32 (BitVec.ofNat 32 n)
  | "i64" => .i64 (BitVec.ofNat 64 n)
  | "f32" => .f32 (BitVec.ofNat 32 n)
  | "f64" => .f64 (BitVec.ofNat 64 n)
  | _ => .v128 (BitVec.ofNat 128 n)

def showVal : Val → String
  | .i32 v => s!"i32:{v.toNat}"
  | .i64 v => s!"i64:{v.toNat}"
  | .f32 v => s!"f32:{v.toNat}"
  | .f64 v => s!"f64:{v.toNat}"
  | .v128 v => s!"v128:{v.toNat}"
  | .ref n i => s!"ref:{n}:{i}"

def str (j : Json) (k : String) : String := (j.getObjValD k).getStr?.toOption.getD ""
def nat (j : Json) (k : String) : Nat := (j.getObjValD k).getNat?.toOption.getD 0
def arr (j : Json) (k : String) : Array Json := (j.getObjValD k).getArr?.toOption.getD #[]
def jstr (j : Json) : String := j.getStr?.toOption.getD ""

def typed (j : Json) : Val :=
  match j.getArr?.toOption with
  | some #[t, v] => parseVal (jstr t) (jstr v)
  | _ => .i32 0

def quote (s : String) : String := "\"" ++ s ++ "\""

-- The module the model runs, and its first state but for the case's window and globals; `none` with the reason if a
-- body does not decode (an instruction not admitted, a broken structure).
def loadModule (l : Json) (stub : Bool := false) : Except String (IlkLean.Wasm.Module × List Val × Nat × List (Nat × Array (BitVec 8))) := do
  let types := (arr l "types").toList.map fun t =>
    match t.getArr?.toOption with
    | some #[ps, rs] => ((ps.getArr?.toOption.getD #[]).toList.map (valTy ∘ jstr),
                         (rs.getArr?.toOption.getD #[]).toList.map (valTy ∘ jstr))
    | _ => ([], [])
  let mut funcs : List Func := []
  let mut k := 0
  for f in arr l "funcs" do
    let (ps, rs) := types[nat f "type"]!
    match decodeBody (hexBytes (str f "body")).toList with
    | none =>
      if stub then funcs := funcs ++ [{ params := ps, results := rs, locals := [], body := [.unreachable, .end_] }]
      else throw s!"function {k} does not decode"
    | some body => funcs := funcs ++ [{ params := ps, results := rs, locals := (arr f "locals").toList.map (valTy ∘ jstr), body }]
    k := k + 1
  let globals := (arr l "globals").toList.map typed
  let data := (arr l "data").toList.map fun d =>
    match d.getArr?.toOption with
    | some #[a, h] => (a.getNat?.toOption.getD 0, hexBytes (jstr h))
    | _ => (0, #[])
  return ({ types, funcs, maxPages := min (nat l "max") 65536 }, globals, nat l "min", data)

def runCase (m : IlkLean.Wasm.Module) (globals0 : List Val) (pages : Nat) (data : List (Nat × Array (BitVec 8))) (c : Json)
    (fuel : Nat) : String :=
  let (wbase, wbytes) := match (c.getObjValD "win").getArr?.toOption with
    | some #[b, h] => (b.getNat?.toOption.getD 0, hexBytes (jstr h))
    | _ => (0, #[])
  let wend := wbase + wbytes.size
  let mem : Mem := fun a =>
    if wbase ≤ a ∧ a < wend then wbytes[a - wbase]!
    else match data.find? (fun (b, bs) => b ≤ a ∧ a < b + bs.size) with
      | some (b, bs) => bs[a - b]!
      | none => 0
  let globals := match (c.getObjValD "glob").getArr?.toOption with
    | some g => g.toList.map typed
    | none => globals0
  let args := (arr c "args").toList.map typed
  let s0 : State := { stack := [], frames := [], globals, mem, pages }
  let (r, log) := invoke m (nat c "f") args s0 fuel
  let (trapped, results, s) := match r with
    | .done vs s => (0, vs, s)
    | .trap _ s => (1, [], s)
    | .invalid w s => (2, [.i32 0, .i32 (BitVec.ofNat 32 w.length)], s)
    | .fuel s => (3, [], s)
  let win := String.join ((List.range wbytes.size).map fun i => toHex2 (s.mem (wbase + i)).toNat)
  let stored := log.flatMap fun st => (List.range st.len).filterMap fun i =>
    let a := st.addr + i
    if wbase ≤ a ∧ a < wend then none else some s!"[{a},{(s.mem a).toNat}]"
  let res := ",".intercalate (results.map (quote ∘ showVal))
  let glob := ",".intercalate (s.globals.map (quote ∘ showVal))
  s!"[{trapped},[{res}],\"{win}\",[{",".intercalate stored}],{s.pages},[{glob}]]"

def tyName : ValTy → String
  | .i32 => "i32" | .i64 => "i64" | .f32 => "f32" | .f64 => "f64" | .v128 => "v128" | .funcref => "funcref" | .externref => "externref"

def btName : BlockType → String
  | .empty => "e" | .val t => "v:" ++ tyName t | .idx i => s!"x:{i}"

def wName : Width → String | .w32 => "i32" | .w64 => "i64"
def iunName : IUn → String | .clz => "clz" | .ctz => "ctz" | .popcnt => "popcnt"
def ibinName : IBin → String
  | .add => "add" | .sub => "sub" | .mul => "mul" | .divU => "div_u" | .and => "and" | .or => "or" | .shl => "shl"
  | .shrS => "shr_s" | .shrU => "shr_u"
def irelName : IRel → String
  | .eq => "eq" | .ne => "ne" | .ltS => "lt_s" | .ltU => "lt_u" | .gtS => "gt_s" | .gtU => "gt_u" | .leS => "le_s"
  | .leU => "le_u" | .geS => "ge_s" | .geU => "ge_u"
def loadName : LoadOp → String
  | .i32 => "i32.load" | .i64 => "i64.load" | .i32_8u => "i32.load8_u" | .i32_16u => "i32.load16_u" | .v128 => "v128.load"
def storeName : StoreOp → String
  | .i32 => "i32.store" | .i32_8 => "i32.store8" | .i32_16 => "i32.store16" | .v128 => "v128.store"
def vrelName : VRel → String | .eq => "i8x16.eq" | .ltS => "i8x16.lt_s" | .ltU => "i8x16.lt_u" | .geU => "i8x16.ge_u"

-- One instruction in the form decode_parity.py writes from wasm.py.
def showInstr : Instr → String
  | .unreachable => "unreachable" | .block bt e => s!"block {btName bt} {e}" | .loop bt => s!"loop {btName bt}"
  | .if_ bt el e => s!"if {btName bt} {el} {e}" | .else_ e => s!"else {e}" | .end_ => "end"
  | .br l => s!"br {l}" | .brIf l => s!"br_if {l}" | .brTable ls d => s!"br_table {ls} {d}" | .ret => "return"
  | .call f => s!"call {f}" | .select => "select" | .localGet i => s!"local.get {i}" | .localSet i => s!"local.set {i}"
  | .globalGet i => s!"global.get {i}" | .globalSet i => s!"global.set {i}"
  | .load op o => s!"{loadName op} {o}" | .store op o => s!"{storeName op} {o}"
  | .memorySize => "memory.size" | .memoryGrow => "memory.grow" | .memoryCopy => "memory.copy" | .memoryFill => "memory.fill"
  | .i32Const v => s!"i32.const {v.toNat}" | .i64Const v => s!"i64.const {v.toNat}" | .f64Const v => s!"f64.const {v.toNat}"
  | .v128Const v => s!"v128.const {v.toNat}"
  | .iUn w op => s!"{wName w}.{iunName op}" | .iEqz w => s!"{wName w}.eqz" | .iBin w op => s!"{wName w}.{ibinName op}"
  | .iRel w op => s!"{wName w}.{irelName op}" | .i32WrapI64 => "i32.wrap_i64"
  | .i64ExtendI32 true => "i64.extend_i32_s" | .i64ExtendI32 false => "i64.extend_i32_u"
  | .i64TruncF64U => "i64.trunc_f64_u" | .f64ReinterpretI64 => "f64.reinterpret_i64" | .f64Trunc => "f64.trunc"
  | .f64Eq => "f64.eq" | .f64Lt => "f64.lt" | .vRel op => vrelName op | .vOr => "v128.or" | .vAnyTrue => "v128.any_true"
  | .vBitmask => "i8x16.bitmask"

def decodeMode (inp outp : String) : IO UInt32 := do
  let h ← IO.FS.Handle.mk outp .write
  for line in (← IO.FS.lines inp) do
    match decodeBody (hexBytes line).toList with
    | none => h.putStrLn "none"
    | some is => h.putStrLn ("; ".intercalate (is.map showInstr))
  h.flush
  return 0

-- A module's first state: its globals, its memory with the active data segments in it, its minimum size.
def initState (globals : List Val) (pages : Nat) (data : List (Nat × Array (BitVec 8))) : State :=
  let mem : Mem := fun a => match data.reverse.find? (fun (b, bs) => b ≤ a ∧ a < b + bs.size) with
    | some (b, bs) => bs[a - b]!
    | none => 0
  { stack := [], frames := [], globals, mem, pages }

def scriptMode (inp outp : String) (fuel : Nat) : IO UInt32 := do
  let h ← IO.FS.Handle.mk outp .write
  for line in (← IO.FS.lines inp) do
    if line.isEmpty then continue
    match Json.parse line with
    | .error e => throw (IO.userError s!"bad json: {e}")
    | .ok j =>
      let id := str j "id"
      match loadModule (j.getObjValD "lean") true with
      | .error e => h.putStrLn s!"\{\"id\":{quote id},\"error\":{quote e}}"
      | .ok (m, g, pages, data) =>
        let mut s := initState g pages data
        let mut outs : Array String := #[]
        for c in arr j "calls" do
          let (r, _) := invoke m (nat c "f") ((arr c "args").toList.map typed) s fuel
          let (t, vs, s') := match r with
            | .done vs s' => (0, vs, s')
            | .trap _ s' => (1, [], s')
            | .invalid _ s' => (2, [], s')
            | .fuel s' => (3, [], s')
          s := s'
          outs := outs.push s!"[{t},[{",".intercalate (vs.map (quote ∘ showVal))}]]"
        h.putStrLn s!"\{\"id\":{quote id},\"out\":[{",".intercalate outs.toList}]}"
  h.flush
  return 0

def main (argv : List String) : IO UInt32 := do
  if argv[0]! == "--decode" then return ← decodeMode argv[1]! argv[2]!
  if argv[0]! == "--script" then return ← scriptMode argv[1]! argv[2]! 2000000
  let inp := argv[0]!
  let outp := argv[1]!
  let fuel := match argv.drop 2 with
    | "--fuel" :: n :: _ => n.toNat!
    | _ => 2000000
  let h ← IO.FS.Handle.mk outp .write
  for line in (← IO.FS.lines inp) do
    if line.isEmpty then continue
    match Json.parse line with
    | .error e => throw (IO.userError s!"bad json: {e}")
    | .ok j =>
      let id := str j "id"
      match loadModule (j.getObjValD "lean") with
      | .error e => h.putStrLn s!"\{\"id\":{quote id},\"engine\":\"lean model\",\"error\":{quote e}}"
      | .ok (m, g, pages, data) =>
        let outs := (arr j "cases").toList.map fun c => runCase m g pages data c fuel
        h.putStrLn s!"\{\"id\":{quote id},\"engine\":\"lean model\",\"out\":[{",".intercalate outs}]}"
  h.flush
  return 0
