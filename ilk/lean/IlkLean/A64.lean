-- ILK's minimal AArch64 model: machine state, decoder and step function for the admitted encodings,
-- and the lemmas proofs about cells are built from (Run, Bits, Frame, Sym).
import IlkLean.A64.State
import IlkLean.A64.Decode
import IlkLean.A64.Float
import IlkLean.A64.Sem
import IlkLean.A64.Abi
import IlkLean.A64.Run
import IlkLean.A64.Bits
import IlkLean.A64.Sym
import IlkLean.A64.Setup
import IlkLean.A64.Frame
import IlkLean.A64.Vec
import IlkLean.A64.Mem
import IlkLean.A64.Rows
