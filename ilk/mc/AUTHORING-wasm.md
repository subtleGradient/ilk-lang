A WebAssembly module in the standard text format (WAT), between `<ilk-mc>` and `</ilk-mc>`, in a file named `NAME.ilk.wasm.htm`. `ilk fmt FILE`
reads it, names every line it can't read and says what to write, and otherwise rewrites the file. It writes indices for your `$names`, labels the
blocks that branches name `$L1`, `$L2`, ..., and turns `;; comments` into `<ilk-note>` lines. Leave the header alone, and read the file again
before you edit it. `ilk words FILE -o FILE.wasm` writes the module.

    <ilk-mc>
    (module
      (import "wasi_snapshot_preview1" "fd_write" (func $fd_write (param i32 i32 i32 i32) (result i32)))
      (memory (export "memory") 1)
      (data (i32.const 16) "Hello!\n")
      (func $add (export "add") (param $a i32) (param $b i32) (result i32)
        (local $t i32)
        local.get $a
        local.get $b
        i32.add))

The stack: an instruction takes its operands from the stack and pushes its result. `(i32.add (local.get $a) (local.get $b))` is the same
three instructions, written folded.

    i32.const 5                 push 5                  i64.const, f32.const 1.5, f64.const
    local.get $a                push a local            local.set (pop into it), local.tee (set it and keep the value)
    global.get $g               push a global           global.set
    i32.add                     pop two, push the sum   also: sub mul div_s div_u rem_s rem_u and or xor shl shr_s shr_u rotl rotr
    i32.eqz                     1 if 0, else 0          i32.eq ne lt_s lt_u gt_s gt_u le_s le_u ge_s ge_u: compare two, push 1 or 0
    i32.load offset=8           pop an address, push the 4 bytes at address + 8. i32.load8_u: 1 byte; i64.load; align=1 if unaligned
    i32.store                   pop a value and an address, store the value. i32.store8, i64.store
    memory.copy                 pop dest, src, length. memory.fill: dest, byte, length
    v128.const f32x4 1 2 3 4    push four numbers as one value. `ilk fmt` writes them as numbers when the next instruction takes four numbers,
                                and as hex (`i32x4 0x3f800000 …`) when it doesn't
    f32x4.mul                   pop two, push the four products. Also: add sub div min max pmin pmax sqrt abs neg nearest
    v128.load                   pop an address, push 16 bytes. v128.load32_zero: 4 bytes, the rest 0; v128.store
    i64.extend_i32_u            i32 -> i64.            i32.wrap_i64: i64 -> i32
    call $f                     call a function: its params come off the stack, its results go on
    drop                        pop and forget          select: pop c, b, a; push a if c is not 0, else b
    block $out ... end          a block; `br $out` jumps to its end
    loop $again ... end         a loop; `br $again` jumps back to its start
    br_if $out                  pop a value; jump if it is not 0
    if ... else ... end         pop a value; run the first part if it is not 0, else the second
    br_table $a $b $default     pop i; jump to the i-th label, or the last one
    return                      leave the function with the values on the stack
    unreachable                 trap

`(@bytes "…")` at the end of a line and `(@raw "…")` keep bytes exactly as a tool wrote them. You don't write them; `ilk fmt` keeps them. Names
from before 2019 (`get_local`, `i32.wrap/i64`) are errors that name the current spelling.
