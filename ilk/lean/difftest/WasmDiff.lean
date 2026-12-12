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
def loadModule (l : Json) : Except String (IlkLean.Wasm.Module × List Val × Nat × List (Nat × Array (BitVec 8))) := do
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
    | none => throw s!"function {k} does not decode"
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

def main (argv : List String) : IO UInt32 := do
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
