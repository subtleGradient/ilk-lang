-- ILK's WebAssembly model: syntax, decoder, numerics and step function for the admitted instructions (ADMISSIONS.md,
-- subset.toml [wasm]); checked against four engines by difftest/wasm/. Independent of IlkLean.A64.
import IlkLean.Wasm.Syntax
import IlkLean.Wasm.Decode
import IlkLean.Wasm.Num
import IlkLean.Wasm.Sem
