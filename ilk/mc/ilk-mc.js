/* ilk-mc.js: the viewer for machine-code listings (<col>.ilk.<isa>.htm). Design: proto/notes/ilk-mc-listing-design.md.
 *
 * One plain classic script: no build step, no dependencies, no fetch. Classic, because browsers refuse module
 * scripts on file://. A listing loads it with `<script defer src="…/ilk/mc/ilk-mc.js">`. It defines <ilk-mc>, which
 * replaces the plain text body with a coloured, clickable view. Without it the listing stays readable static HTML.
 *
 * What it adds:
 *  - colour by instruction class (the table's `class`), with a legend whose chips focus one class;
 *  - labels and branches you can click (a branch jumps to its label, a label lights up what branches to it);
 *  - what a line does, in plain words with its own registers and numbers (say.toml): on hover, on a tap, or with the arrow
 *    keys when the listing has focus. Under the words, for those who want it: the offset, the raw word, Arm's name for the
 *    encoding and its fields. The text is an alias where Arm prefers one, so this is where `mov x0, x1` shows that it is ORR;
 *  - `story`: what the program does for someone, told without code, and comments between the lines that say which lines do which
 *    part of it; pointing at a part lights its lines, and at a line its part. A language model's reading, kept in <name>.gloss.js
 *    beside the listing (gloss.py) and shown only while its key is that of the lines on the page;
 *  - `in words`: the same words beside every line (under it on a narrow screen), to read a listing from top to bottom;
 *  - notes and annotations inline, and an offset/hex gutter;
 *  - `save .wasm` on a WebAssembly listing: the module it describes, assembled here (assembleWasm, held equal to wasm.py).
 *
 * The tables and words below are a generated copy of ilk/mc/{a64,wasm,say}.toml: regenerate it with `python3 ilk/mc/mkjs.py`,
 * and `python3 ilk/mc/mkjs.py --check` (run by ilk/mc/test_mc.py) fails when they differ. File:// can't fetch
 * the TOML, which is why the copy exists. Everything else here is table interpretation: nothing per instruction.
 */
(function (root) {
  'use strict';

  /* ilk-mc:table:begin (generated from the TOML by ilk/mc/mkjs.py; do not edit by hand) */
const TABLES = {"a64":{"ops":[{"name":"add.e","pat":"10001011001 mmmmm ooo iii nnnnn ddddd","f":"d:XS n:XS m:X o:U i:U","class":"alu","arm":"ADD_64_addsub_ext","undef":["i>4"],"asm":["d=31 o=3 i=0 => add {d}, {n}, {m}","n=31 o=3 i=0 => add {d}, {n}, {m}","d=31 o=3 => add {d}, {n}, {m}, lsl #{i}","n=31 o=3 => add {d}, {n}, {m}, lsl #{i}","i=0 => add {d}, {n}, {m}, {o:extx}","=> add {d}, {n}, {m}, {o:extx} #{i:amount}","i=0 => add {d}, {n}, {m:w}, {o:extw}","=> add {d}, {n}, {m:w}, {o:extw} #{i:amount}"]},{"name":"sub.e","pat":"11001011001 mmmmm ooo iii nnnnn ddddd","f":"d:XS n:XS m:X o:U i:U","class":"alu","arm":"SUB_64_addsub_ext","undef":["i>4"],"asm":["d=31 o=3 i=0 => sub {d}, {n}, {m}","n=31 o=3 i=0 => sub {d}, {n}, {m}","d=31 o=3 => sub {d}, {n}, {m}, lsl #{i}","n=31 o=3 => sub {d}, {n}, {m}, lsl #{i}","i=0 => sub {d}, {n}, {m}, {o:extx}","=> sub {d}, {n}, {m}, {o:extx} #{i:amount}","i=0 => sub {d}, {n}, {m:w}, {o:extw}","=> sub {d}, {n}, {m:w}, {o:extw} #{i:amount}"]},{"name":"add.r","pat":"F0001011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"alu","arm":"ADD_32_addsub_shift ADD_64_addsub_shift","undef":["h=3","F=0 i>31"],"asm":["h=0 i=0 => add {d}, {n}, {m}","=> add {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"sub.r","pat":"F1001011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"alu","arm":"SUB_32_addsub_shift SUB_64_addsub_shift","undef":["h=3","F=0 i>31"],"asm":["n=31 h=0 i=0 => neg {d}, {m}","n=31 => neg {d}, {m}, {h:shift} #{i}","h=0 i=0 => sub {d}, {n}, {m}","=> sub {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"subs.r","pat":"F1101011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"alu","arm":"SUBS_32_addsub_shift SUBS_64_addsub_shift","undef":["h=3","F=0 i>31"],"asm":["d=31 h=0 i=0 => cmp {n}, {m}","d=31 => cmp {n}, {m}, {h:shift} #{i}","n=31 h=0 i=0 => negs {d}, {m}","n=31 => negs {d}, {m}, {h:shift} #{i}","h=0 i=0 => subs {d}, {n}, {m}","=> subs {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"and.r","pat":"F0001010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"AND_32_log_shift AND_64_log_shift","undef":["F=0 i>31"],"asm":["h=0 i=0 => and {d}, {n}, {m}","=> and {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"ands.r","pat":"F1101010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"ANDS_32_log_shift ANDS_64_log_shift","undef":["F=0 i>31"],"asm":["d=31 h=0 i=0 => tst {n}, {m}","d=31 => tst {n}, {m}, {h:shift} #{i}","h=0 i=0 => ands {d}, {n}, {m}","=> ands {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"orr.r","pat":"F0101010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"ORR_32_log_shift ORR_64_log_shift","undef":["F=0 i>31"],"asm":["n=31 h=0 i=0 => mov {d}, {m}","h=0 i=0 => orr {d}, {n}, {m}","=> orr {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"orn.r","pat":"F0101010 hh 1 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"ORN_32_log_shift ORN_64_log_shift","undef":["F=0 i>31"],"asm":["n=31 h=0 i=0 => mvn {d}, {m}","n=31 => mvn {d}, {m}, {h:shift} #{i}","h=0 i=0 => orn {d}, {n}, {m}","=> orn {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"eor.r","pat":"F1001010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"EOR_32_log_shift EOR_64_log_shift","undef":["F=0 i>31"],"asm":["h=0 i=0 => eor {d}, {n}, {m}","=> eor {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"add.i","pat":"F00100010 h iiiiiiiiiiii nnnnn ddddd","f":"F:Z d:RS n:RS i:U h:U","class":"alu","arm":"ADD_32_addsub_imm ADD_64_addsub_imm","asm":["d=31 i=0 h=0 => mov {d}, {n}","n=31 i=0 h=0 => mov {d}, {n}","=> add {d}, {n}, #{i:imm12}","h=1 => add {d}, {n}, #{i}, lsl #12"]},{"name":"sub.i","pat":"F10100010 h iiiiiiiiiiii nnnnn ddddd","f":"F:Z d:RS n:RS i:U h:U","class":"alu","arm":"SUB_32_addsub_imm SUB_64_addsub_imm","asm":["=> sub {d}, {n}, #{i:imm12}","h=1 => sub {d}, {n}, #{i}, lsl #12"]},{"name":"subs.i","pat":"F11100010 h iiiiiiiiiiii nnnnn ddddd","f":"F:Z d:R n:RS i:U h:U","class":"alu","arm":"SUBS_32S_addsub_imm SUBS_64S_addsub_imm","asm":["d=31 => cmp {n}, #{i:imm12}","d=31 h=1 => cmp {n}, #{i}, lsl #12","=> subs {d}, {n}, #{i:imm12}","h=1 => subs {d}, {n}, #{i}, lsl #12"]},{"name":"and.i","pat":"100100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","arm":"AND_64_log_imm","asm":["=> and {d}, {n}, #{r:mask}"]},{"name":"and.iw","pat":"0001001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:WS n:W r:U k:U","class":"logic","arm":"AND_32_log_imm","asm":["=> and {d}, {n}, #{r:mask}"]},{"name":"ands.i","pat":"111100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:X n:X N:U r:U k:U","class":"logic","arm":"ANDS_64S_log_imm","asm":["d=31 => tst {n}, #{r:mask}","=> ands {d}, {n}, #{r:mask}"]},{"name":"ands.iw","pat":"0111001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:W n:W r:U k:U","class":"logic","arm":"ANDS_32S_log_imm","asm":["d=31 => tst {n}, #{r:mask}","=> ands {d}, {n}, #{r:mask}"]},{"name":"orr.i","pat":"101100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","arm":"ORR_64_log_imm","asm":["n=31 => mov {d}, #{r:maskmov}","=> orr {d}, {n}, #{r:mask}"]},{"name":"orr.iw","pat":"0011001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:WS n:W r:U k:U","class":"logic","arm":"ORR_32_log_imm","asm":["n=31 => mov {d}, #{r:maskmov}","=> orr {d}, {n}, #{r:mask}"]},{"name":"eor.i","pat":"110100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","arm":"EOR_64_log_imm","asm":["=> eor {d}, {n}, #{r:mask}"]},{"name":"eor.iw","pat":"0101001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:WS n:W r:U k:U","class":"logic","arm":"EOR_32_log_imm","asm":["=> eor {d}, {n}, #{r:mask}"]},{"name":"ubfm","pat":"F10100110F rrrrrr kkkkkk nnnnn ddddd","f":"F:Z d:R n:R r:U k:U","class":"logic","arm":"UBFM_32M_bitfield UBFM_64M_bitfield","where":"F=0,3","undef":["F=0 r>31","F=0 k>31"],"asm":["F=3 k=63 => lsr {d}, {n}, #{r}","F=0 k=31 => lsr {d}, {n}, #{r}","F=3 k!=63 r=@k+1 => lsl {d}, {n}, #{k:left}","F=0 k!=31 r=@k+1 => lsl {d}, {n}, #{k:left}","F=0 r=0 k=7 => uxtb {d}, {n}","F=0 r=0 k=15 => uxth {d}, {n}","k<@r => ubfiz {d}, {n}, #{r:lsb}, #{k:plus1}","=> ubfx {d}, {n}, #{r}, #{k:width}","=> ubfm {d}, {n}, #{r}, #{k}"]},{"name":"sbfm","pat":"F00100110F rrrrrr kkkkkk nnnnn ddddd","f":"F:Z d:R n:R r:U k:U","class":"logic","arm":"SBFM_32M_bitfield SBFM_64M_bitfield","where":"F=0,3","undef":["F=0 r>31","F=0 k>31"],"asm":["F=3 k=63 => asr {d}, {n}, #{r}","F=0 k=31 => asr {d}, {n}, #{r}","r=0 k=7 => sxtb {d}, {n:w}","r=0 k=15 => sxth {d}, {n:w}","F=3 r=0 k=31 => sxtw {d}, {n:w}","k<@r => sbfiz {d}, {n}, #{r:lsb}, #{k:plus1}","=> sbfx {d}, {n}, #{r}, #{k:width}","=> sbfm {d}, {n}, #{r}, #{k}"]},{"name":"lslv","pat":"F0011010110 mmmmm 001000 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"logic","arm":"LSLV_32_dp_2src LSLV_64_dp_2src","asm":["=> lsl {d}, {n}, {m}","=> lslv {d}, {n}, {m}"]},{"name":"lsrv","pat":"F0011010110 mmmmm 001001 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"logic","arm":"LSRV_32_dp_2src LSRV_64_dp_2src","asm":["=> lsr {d}, {n}, {m}","=> lsrv {d}, {n}, {m}"]},{"name":"asrv","pat":"F0011010110 mmmmm 001010 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"logic","arm":"ASRV_32_dp_2src ASRV_64_dp_2src","asm":["=> asr {d}, {n}, {m}","=> asrv {d}, {n}, {m}"]},{"name":"movz","pat":"110100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","arm":"MOVZ_64_movewide","asm":["i!=0 => mov {d}, #{i:wide}","h=0 => mov {d}, #{i}","h=0 => movz {d}, #{i}","=> movz {d}, #{i}, lsl #{h:x16}"]},{"name":"movz.w","pat":"0101001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","arm":"MOVZ_32_movewide","asm":["i!=0 => mov {d}, #{i:wide}","h=0 => mov {d}, #{i}","h=0 => movz {d}, #{i}","=> movz {d}, #{i}, lsl #{h:x16}"]},{"name":"movn","pat":"100100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","arm":"MOVN_64_movewide","asm":["i!=0 => mov {d}, #{i:notwide}","i=0 h=0 => mov {d}, #{i:notwide}","h=0 => movn {d}, #{i}","=> movn {d}, #{i}, lsl #{h:x16}"]},{"name":"movn.w","pat":"0001001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","arm":"MOVN_32_movewide","asm":["i!=0 i!=65535 => mov {d}, #{i:notwide}","i=0 h=0 => mov {d}, #{i:notwide}","h=0 => movn {d}, #{i}","=> movn {d}, #{i}, lsl #{h:x16}"]},{"name":"movk","pat":"111100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","arm":"MOVK_64_movewide","asm":["h=0 => movk {d}, #{i}","=> movk {d}, #{i}, lsl #{h:x16}"]},{"name":"movk.w","pat":"0111001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","arm":"MOVK_32_movewide","asm":["h=0 => movk {d}, #{i}","=> movk {d}, #{i}, lsl #{h:x16}"]},{"name":"madd","pat":"F0011011000 mmmmm 0 aaaaa nnnnn ddddd","f":"F:Z d:R n:R m:R a:R","class":"alu","arm":"MADD_32A_dp_3src MADD_64A_dp_3src","asm":["a=31 => mul {d}, {n}, {m}","=> madd {d}, {n}, {m}, {a}"]},{"name":"msub","pat":"F0011011000 mmmmm 1 aaaaa nnnnn ddddd","f":"F:Z d:R n:R m:R a:R","class":"alu","arm":"MSUB_32A_dp_3src MSUB_64A_dp_3src","asm":["a=31 => mneg {d}, {n}, {m}","=> msub {d}, {n}, {m}, {a}"]},{"name":"udiv","pat":"F0011010110 mmmmm 000010 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"alu","arm":"UDIV_32_dp_2src UDIV_64_dp_2src","asm":["=> udiv {d}, {n}, {m}"]},{"name":"sdiv","pat":"F0011010110 mmmmm 000011 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"alu","arm":"SDIV_32_dp_2src SDIV_64_dp_2src","asm":["=> sdiv {d}, {n}, {m}"]},{"name":"csel","pat":"F0011010100 mmmmm cccc 00 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSEL_32_condsel CSEL_64_condsel","asm":["=> csel {d}, {n}, {m}, {c}"]},{"name":"csinc","pat":"F0011010100 mmmmm cccc 01 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSINC_32_condsel CSINC_64_condsel","asm":["n=31 m=31 c<14 => cset {d}, {c:inv}","m=@n c<14 => cinc {d}, {n}, {c:inv}","=> csinc {d}, {n}, {m}, {c}"]},{"name":"csinv","pat":"F1011010100 mmmmm cccc 00 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSINV_32_condsel CSINV_64_condsel","asm":["n=31 m=31 c<14 => csetm {d}, {c:inv}","m=@n c<14 => cinv {d}, {n}, {c:inv}","=> csinv {d}, {n}, {m}, {c}"]},{"name":"csneg","pat":"F1011010100 mmmmm cccc 01 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSNEG_32_condsel CSNEG_64_condsel","asm":["m=@n c<14 => cneg {d}, {n}, {c:inv}","=> csneg {d}, {n}, {m}, {c}"]},{"name":"adr","pat":"0 ll 10000 iiiiiiiiiiiiiiiiiii ddddd","f":"d:X A:ADR","class":"move","arm":"ADR_only_pcreladdr","asm":["=> adr {d}, {A:to}"]},{"name":"b","pat":"000101 iiiiiiiiiiiiiiiiiiiiiiiiii","f":"i:B26","class":"branch","arm":"B_only_branch_imm","asm":["=> b {i:to}"]},{"name":"bl","pat":"100101 iiiiiiiiiiiiiiiiiiiiiiiiii","f":"i:B26","class":"branch","arm":"BL_only_branch_imm","asm":["=> bl {i:to}"]},{"name":"b.c","pat":"01010100 iiiiiiiiiiiiiiiiiii 0 cccc","f":"c:C i:B19","class":"branch","arm":"B_only_condbranch","asm":["=> b.{c} {i:to}"]},{"name":"cbz","pat":"F0110100 iiiiiiiiiiiiiiiiiii ttttt","f":"F:Z t:R i:B19","class":"branch","arm":"CBZ_32_compbranch CBZ_64_compbranch","asm":["=> cbz {t}, {i:to}"]},{"name":"cbnz","pat":"F0110101 iiiiiiiiiiiiiiiiiii ttttt","f":"F:Z t:R i:B19","class":"branch","arm":"CBNZ_32_compbranch CBNZ_64_compbranch","asm":["=> cbnz {t}, {i:to}"]},{"name":"tbz","pat":"b0110110 bbbbb iiiiiiiiiiiiii ttttt","f":"t:W b:U i:B14","class":"branch","arm":"TBZ_only_testbranch","asm":["=> tbz {t:bitreg}, #{b:bit}, {i:to}"]},{"name":"tbnz","pat":"b0110111 bbbbb iiiiiiiiiiiiii ttttt","f":"t:W b:U i:B14","class":"branch","arm":"TBNZ_only_testbranch","asm":["=> tbnz {t:bitreg}, #{b:bit}, {i:to}"]},{"name":"ret","pat":"1101011001011111000000 nnnnn 00000","f":"n:X","class":"branch","arm":"RET_64R_branch_reg","asm":["n=30 => ret","=> ret {n}"]},{"name":"svc","pat":"11010100000 iiiiiiiiiiiiiiii 00001","f":"i:U","class":"branch","arm":"SVC_EX_exception","asm":["=> svc #{i}"]},{"name":"ldr.i","pat":"1F11100101 iiiiiiiiiiii nnnnn ttttt","f":"F:Z t:R n:XS i:U","class":"mem","arm":"LDR_32_ldst_pos LDR_64_ldst_pos","asm":["i=0 => ldr {t}, [{n}]","=> ldr {t}, [{n}, #{i:scaled}]"]},{"name":"ldr.x","pat":"1F111000010 iiiiiiiii pp nnnnn ttttt","f":"F:Z t:R n:XS i:S p:U","class":"mem","arm":"LDUR_32_ldst_unscaled LDUR_64_ldst_unscaled LDR_32_ldst_immpost LDR_64_ldst_immpost LDR_32_ldst_immpre LDR_64_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => ldr {t}, [{n}], #{i}","p=3 => ldr {t}, [{n}, #{i}]!","p=0 i=0 => ldur {t}, [{n}]","p=0 => ldur {t}, [{n}, #{i}]","p=0 => ldr {t}, [{n}, #{i:unscaled}]"]},{"name":"ldr.r","pat":"1F111000011 mmmmm ooo S 10 nnnnn ttttt","f":"F:Z t:R n:XS m:X o:U S:U","class":"mem","arm":"LDR_32_ldst_regoff LDR_64_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => ldr {t}, [{n}, {m}]","o=3 S=1 => ldr {t}, [{n}, {m}, lsl #{S:log2}]","o=7 S=0 => ldr {t}, [{n}, {m}, sxtx]","o=7 S=1 => ldr {t}, [{n}, {m}, sxtx #{S:log2}]","S=0 => ldr {t}, [{n}, {m:w}, {o:extw}]","S=1 => ldr {t}, [{n}, {m:w}, {o:extw} #{S:log2}]"]},{"name":"ldrb.i","pat":"0011100101 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"LDRB_32_ldst_pos","asm":["i=0 => ldrb {t}, [{n}]","=> ldrb {t}, [{n}, #{i}]"]},{"name":"ldrb.x","pat":"00111000010 iiiiiiiii pp nnnnn ttttt","f":"t:W n:XS i:S p:U","class":"mem","arm":"LDURB_32_ldst_unscaled LDRB_32_ldst_immpost LDRB_32_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => ldrb {t}, [{n}], #{i}","p=3 => ldrb {t}, [{n}, #{i}]!","p=0 i=0 => ldurb {t}, [{n}]","p=0 => ldurb {t}, [{n}, #{i}]","p=0 => ldrb {t}, [{n}, #{i:unscaled}]"]},{"name":"ldrb.r","pat":"00111000011 mmmmm ooo S 10 nnnnn ttttt","f":"t:W n:XS m:X o:U S:U","class":"mem","arm":"LDRB_32B_ldst_regoff LDRB_32BL_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => ldrb {t}, [{n}, {m}]","o=3 S=1 => ldrb {t}, [{n}, {m}, lsl #0]","o=7 S=0 => ldrb {t}, [{n}, {m}, sxtx]","o=7 S=1 => ldrb {t}, [{n}, {m}, sxtx #0]","S=0 => ldrb {t}, [{n}, {m:w}, {o:extw}]","S=1 => ldrb {t}, [{n}, {m:w}, {o:extw} #0]"]},{"name":"ldrh.i","pat":"0111100101 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"LDRH_32_ldst_pos","asm":["i=0 => ldrh {t}, [{n}]","=> ldrh {t}, [{n}, #{i:x2}]"]},{"name":"ldrsw.i","pat":"1011100110 iiiiiiiiiiii nnnnn ttttt","f":"t:X n:XS i:U","class":"mem","arm":"LDRSW_64_ldst_pos","asm":["i=0 => ldrsw {t}, [{n}]","=> ldrsw {t}, [{n}, #{i:x4}]"]},{"name":"str.i","pat":"1F11100100 iiiiiiiiiiii nnnnn ttttt","f":"F:Z t:R n:XS i:U","class":"mem","arm":"STR_32_ldst_pos STR_64_ldst_pos","asm":["i=0 => str {t}, [{n}]","=> str {t}, [{n}, #{i:scaled}]"]},{"name":"str.x","pat":"1F111000000 iiiiiiiii pp nnnnn ttttt","f":"F:Z t:R n:XS i:S p:U","class":"mem","arm":"STUR_32_ldst_unscaled STUR_64_ldst_unscaled STR_32_ldst_immpost STR_64_ldst_immpost STR_32_ldst_immpre STR_64_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => str {t}, [{n}], #{i}","p=3 => str {t}, [{n}, #{i}]!","p=0 i=0 => stur {t}, [{n}]","p=0 => stur {t}, [{n}, #{i}]","p=0 => str {t}, [{n}, #{i:unscaled}]"]},{"name":"str.r","pat":"1F111000001 mmmmm ooo S 10 nnnnn ttttt","f":"F:Z t:R n:XS m:X o:U S:U","class":"mem","arm":"STR_32_ldst_regoff STR_64_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => str {t}, [{n}, {m}]","o=3 S=1 => str {t}, [{n}, {m}, lsl #{S:log2}]","o=7 S=0 => str {t}, [{n}, {m}, sxtx]","o=7 S=1 => str {t}, [{n}, {m}, sxtx #{S:log2}]","S=0 => str {t}, [{n}, {m:w}, {o:extw}]","S=1 => str {t}, [{n}, {m:w}, {o:extw} #{S:log2}]"]},{"name":"strb.i","pat":"0011100100 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"STRB_32_ldst_pos","asm":["i=0 => strb {t}, [{n}]","=> strb {t}, [{n}, #{i}]"]},{"name":"strb.x","pat":"00111000000 iiiiiiiii pp nnnnn ttttt","f":"t:W n:XS i:S p:U","class":"mem","arm":"STURB_32_ldst_unscaled STRB_32_ldst_immpost STRB_32_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => strb {t}, [{n}], #{i}","p=3 => strb {t}, [{n}, #{i}]!","p=0 i=0 => sturb {t}, [{n}]","p=0 => sturb {t}, [{n}, #{i}]","p=0 => strb {t}, [{n}, #{i:unscaled}]"]},{"name":"strb.r","pat":"00111000001 mmmmm ooo S 10 nnnnn ttttt","f":"t:W n:XS m:X o:U S:U","class":"mem","arm":"STRB_32B_ldst_regoff STRB_32BL_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => strb {t}, [{n}, {m}]","o=3 S=1 => strb {t}, [{n}, {m}, lsl #0]","o=7 S=0 => strb {t}, [{n}, {m}, sxtx]","o=7 S=1 => strb {t}, [{n}, {m}, sxtx #0]","S=0 => strb {t}, [{n}, {m:w}, {o:extw}]","S=1 => strb {t}, [{n}, {m:w}, {o:extw} #0]"]},{"name":"strh.i","pat":"0111100100 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"STRH_32_ldst_pos","asm":["i=0 => strh {t}, [{n}]","=> strh {t}, [{n}, #{i:x2}]"]},{"name":"ldp","pat":"F010100pp1 iiiiiii aaaaa nnnnn ttttt","f":"F:Z t:R a:R n:XS i:S p:U","class":"mem","arm":"LDP_32_ldstpair_post LDP_64_ldstpair_post LDP_32_ldstpair_off LDP_64_ldstpair_off LDP_32_ldstpair_pre LDP_64_ldstpair_pre","where":"p=1,2,3","undef":["t=@a","p!=2 n=@t n!=31","p!=2 n=@a n!=31"],"asm":["p=2 i=0 => ldp {t}, {a}, [{n}]","p=2 => ldp {t}, {a}, [{n}, #{i:scaled}]","p=1 => ldp {t}, {a}, [{n}], #{i:scaled}","p=3 => ldp {t}, {a}, [{n}, #{i:scaled}]!"]},{"name":"stp","pat":"F010100pp0 iiiiiii aaaaa nnnnn ttttt","f":"F:Z t:R a:R n:XS i:S p:U","class":"mem","arm":"STP_32_ldstpair_post STP_64_ldstpair_post STP_32_ldstpair_off STP_64_ldstpair_off STP_32_ldstpair_pre STP_64_ldstpair_pre","where":"p=1,2,3","undef":["p!=2 n=@t n!=31","p!=2 n=@a n!=31"],"asm":["p=2 i=0 => stp {t}, {a}, [{n}]","p=2 => stp {t}, {a}, [{n}, #{i:scaled}]","p=1 => stp {t}, {a}, [{n}], #{i:scaled}","p=3 => stp {t}, {a}, [{n}, #{i:scaled}]!"]},{"name":"ldp.d+","pat":"0110110011 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"LDP_D_ldstpair_post","undef":["t=@a"],"asm":["=> ldp {t}, {a}, [{n}], #{i:x8}"]},{"name":"ldp.d","pat":"0110110101 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"LDP_D_ldstpair_off","undef":["t=@a"],"asm":["i=0 => ldp {t}, {a}, [{n}]","=> ldp {t}, {a}, [{n}, #{i:x8}]"]},{"name":"stp.d","pat":"0110110100 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"STP_D_ldstpair_off","asm":["i=0 => stp {t}, {a}, [{n}]","=> stp {t}, {a}, [{n}, #{i:x8}]"]},{"name":"stp.d!","pat":"0110110110 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"STP_D_ldstpair_pre","asm":["=> stp {t}, {a}, [{n}, #{i:x8}]!"]},{"name":"ldr.si","pat":"1011110101 iiiiiiiiiiii nnnnn ttttt","f":"t:SR n:XS i:U","class":"vmem","arm":"LDR_S_ldst_pos","asm":["i=0 => ldr {t}, [{n}]","=> ldr {t}, [{n}, #{i:x4}]"]},{"name":"ldr.s","pat":"10111100010 iiiiiiiii pp nnnnn ttttt","f":"t:SR n:XS i:S p:U","class":"vmem","arm":"LDUR_S_ldst_unscaled LDR_S_ldst_immpost LDR_S_ldst_immpre","where":"p=0,1,3","asm":["p=1 => ldr {t}, [{n}], #{i}","p=3 => ldr {t}, [{n}, #{i}]!","p=0 i=0 => ldur {t}, [{n}]","p=0 => ldur {t}, [{n}, #{i}]"]},{"name":"str.si","pat":"1011110100 iiiiiiiiiiii nnnnn ttttt","f":"t:SR n:XS i:U","class":"vmem","arm":"STR_S_ldst_pos","asm":["i=0 => str {t}, [{n}]","=> str {t}, [{n}, #{i:x4}]"]},{"name":"str.s","pat":"10111100000 iiiiiiiii pp nnnnn ttttt","f":"t:SR n:XS i:S p:U","class":"vmem","arm":"STUR_S_ldst_unscaled STR_S_ldst_immpost STR_S_ldst_immpre","where":"p=0,1,3","asm":["p=1 => str {t}, [{n}], #{i}","p=3 => str {t}, [{n}, #{i}]!","p=0 i=0 => stur {t}, [{n}]","p=0 => stur {t}, [{n}, #{i}]"]},{"name":"add.v","pat":"0 q 001110 zz 1 mmmmm 100001 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"ADD_asimdsame_only","undef":["q=0 z=3"],"asm":["=> add {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"sub.v","pat":"0 q 101110 zz 1 mmmmm 100001 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"SUB_asimdsame_only","undef":["q=0 z=3"],"asm":["=> sub {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"cmeq.v","pat":"0 q 101110 zz 1 mmmmm 100011 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"CMEQ_asimdsame_only","undef":["q=0 z=3"],"asm":["=> cmeq {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"cmge.v","pat":"0 q 001110 zz 1 mmmmm 001111 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"CMGE_asimdsame_only","undef":["q=0 z=3"],"asm":["=> cmge {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"cmeq.0","pat":"0 q 001110 zz 100000100110 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","arm":"CMEQ_asimdmisc_Z","undef":["q=0 z=3"],"asm":["=> cmeq {d}.{T}, {n}.{T}, #0"]},{"name":"cmge.0","pat":"0 q 101110 zz 100000100010 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","arm":"CMGE_asimdmisc_Z","undef":["q=0 z=3"],"asm":["=> cmge {d}.{T}, {n}.{T}, #0"]},{"name":"abs.v","pat":"0 q 001110 zz 100000101110 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","arm":"ABS_asimdmisc_R","undef":["q=0 z=3"],"asm":["=> abs {d}.{T}, {n}.{T}"]},{"name":"and.v","pat":"0 q 001110001 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"AND_asimdsame_only","asm":["=> and {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"bic.v","pat":"0 q 001110011 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"BIC_asimdsame_only","asm":["=> bic {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"orr.v","pat":"0 q 001110101 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"ORR_asimdsame_only","asm":["m=@n => mov {d}.{q:b}, {n}.{q:b}","=> orr {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"bit.v","pat":"0 q 101110101 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"BIT_asimdsame_only","asm":["=> bit {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"shl.v","pat":"0 q 0011110 iiiiiii 010101 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vint","arm":"SHL_asimdshf_R","asm":["=> shl {d}.{i:shT}, {n}.{i:shT}, #{i:shl}"]},{"name":"ushll","pat":"0 q 1011110 iiiiiii 101001 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vint","arm":"USHLL_asimdshf_L","undef":["i<8","i>63"],"asm":["i=8 q=0 => uxtl {d}.8h, {n}.8b","i=8 q=1 => uxtl2 {d}.8h, {n}.16b","i=16 q=0 => uxtl {d}.4s, {n}.4h","i=16 q=1 => uxtl2 {d}.4s, {n}.8h","i=32 q=0 => uxtl {d}.2d, {n}.2s","i=32 q=1 => uxtl2 {d}.2d, {n}.4s","i>7 i<16 q=0 => ushll {d}.8h, {n}.{i:shT}, #{i:shl}","i>7 i<16 q=1 => ushll2 {d}.8h, {n}.{i:shT}, #{i:shl}","i>15 i<32 q=0 => ushll {d}.4s, {n}.{i:shT}, #{i:shl}","i>15 i<32 q=1 => ushll2 {d}.4s, {n}.{i:shT}, #{i:shl}","i>31 i<64 q=0 => ushll {d}.2d, {n}.{i:shT}, #{i:shl}","i>31 i<64 q=1 => ushll2 {d}.2d, {n}.{i:shT}, #{i:shl}"]},{"name":"sqxtun","pat":"0 q 101110 zz 100001001010 nnnnn ddddd","f":"q:Q z:U d:V n:V","class":"vint","arm":"SQXTUN_asimdmisc_N","undef":["z=3"],"asm":["z=0 q=0 => sqxtun {d}.8b, {n}.8h","z=0 q=1 => sqxtun2 {d}.16b, {n}.8h","z=1 q=0 => sqxtun {d}.4h, {n}.4s","z=1 q=1 => sqxtun2 {d}.8h, {n}.4s","z=2 q=0 => sqxtun {d}.2s, {n}.2d","z=2 q=1 => sqxtun2 {d}.4s, {n}.2d"]},{"name":"uqxtn","pat":"0 q 101110 zz 100001010010 nnnnn ddddd","f":"q:Q z:U d:V n:V","class":"vint","arm":"UQXTN_asimdmisc_N","undef":["z=3"],"asm":["z=0 q=0 => uqxtn {d}.8b, {n}.8h","z=0 q=1 => uqxtn2 {d}.16b, {n}.8h","z=1 q=0 => uqxtn {d}.4h, {n}.4s","z=1 q=1 => uqxtn2 {d}.8h, {n}.4s","z=2 q=0 => uqxtn {d}.2s, {n}.2d","z=2 q=1 => uqxtn2 {d}.4s, {n}.2d"]},{"name":"dup.g","pat":"0 q 001110000 iiiii 000011 nnnnn ddddd","f":"q:Q d:V n:W i:U","class":"vmove","arm":"DUP_asimdins_DR_r","asm":["=> dup {d}.{i:dupT}, {n:wx}"]},{"name":"dup.e","pat":"0 q 001110000 iiiii 000001 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vmove","arm":"DUP_asimdins_DV_v","asm":["=> dup {d}.{i:elT}, {n}.{i:el}[{i:idx}]"]},{"name":"ins.g","pat":"01001110000 iiiii 000111 nnnnn ddddd","f":"d:V i:U n:W","class":"vmove","arm":"INS_asimdins_IR_r","asm":["=> mov {d}.{i:el}[{i:idx}], {n:wx}","=> ins {d}.{i:el}[{i:idx}], {n:wx}"]},{"name":"movi.s","pat":"0 q 00111100000 iii 0 hh 0 01 iiiii ddddd","f":"q:Q d:V i:U h:U","class":"vmove","arm":"MOVI_asimdimm_L_sl","asm":["h=0 => movi {d}.{q:s}, #{i}","=> movi {d}.{q:s}, #{i}, lsl #{h:x8}"]},{"name":"movi.b","pat":"0 q 00111100000 iii 1110 01 iiiii ddddd","f":"q:Q d:V i:U","class":"vmove","arm":"MOVI_asimdimm_N_b","asm":["=> movi {d}.{q:b}, #{i}"]},{"name":"fmov.v","pat":"0 q 00111100000 iii 1111 01 iiiii ddddd","f":"q:Q d:V i:U","class":"vmove","arm":"FMOV_asimdimm_S_s","asm":["=> fmov {d}.{q:s}, #{i:fp8}"]},{"name":"fadd","pat":"0 q 0011100 s 1 mmmmm 110101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FADD_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fadd {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fsub","pat":"0 q 0011101 s 1 mmmmm 110101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FSUB_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fsub {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fmul","pat":"0 q 1011100 s 1 mmmmm 110111 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMUL_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmul {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fdiv","pat":"0 q 1011100 s 1 mmmmm 111111 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FDIV_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fdiv {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fcvtl","pat":"0 q 0011100 s 100001 011110 nnnnn ddddd","f":"q:Q s:U d:V n:V","class":"vfp","arm":"FCVTL_asimdmisc_L","asm":["s=1 q=0 => fcvtl {d}.2d, {n}.2s","s=1 q=1 => fcvtl2 {d}.2d, {n}.4s","s=0 q=0 => fcvtl {d}.4s, {n}.4h","s=0 q=1 => fcvtl2 {d}.4s, {n}.8h"]},{"name":"fcvtn","pat":"0 q 0011100 s 100001 011010 nnnnn ddddd","f":"q:Q s:U d:V n:V","class":"vfp","arm":"FCVTN_asimdmisc_N","asm":["s=1 q=0 => fcvtn {d}.2s, {n}.2d","s=1 q=1 => fcvtn2 {d}.4s, {n}.2d","s=0 q=0 => fcvtn {d}.4h, {n}.4s","s=0 q=1 => fcvtn2 {d}.8h, {n}.4s"]},{"name":"fmax","pat":"0 q 0011100 s 1 mmmmm 111101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMAX_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmax {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fmla","pat":"0 q 0011100 s 1 mmmmm 110011 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMLA_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmla {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fmls","pat":"0 q 0011101 s 1 mmmmm 110011 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMLS_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmls {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fabs","pat":"0 q 0011101 s 100000111110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FABS_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> fabs {d}.{T}, {n}.{T}"]},{"name":"fcmlt.0","pat":"0 q 0011101 s 100000111010 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FCMLT_asimdmisc_FZ","undef":["q=0 s=1"],"asm":["=> fcmlt {d}.{T}, {n}.{T}, #0.0"]},{"name":"ucvtf.v","pat":"0 q 1011100 s 100001110110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"UCVTF_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> ucvtf {d}.{T}, {n}.{T}"]},{"name":"fcvtzs","pat":"0 q 0011101 s 100001101110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FCVTZS_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> fcvtzs {d}.{T}, {n}.{T}"]},{"name":"frintn","pat":"0 q 0011100 s 100001100010 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FRINTN_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> frintn {d}.{T}, {n}.{T}"]},{"name":"fsqrt","pat":"0 q 1011101 s 100001111110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FSQRT_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> fsqrt {d}.{T}, {n}.{T}"]},{"name":"fmla.e","pat":"0 q 0011111 s L M mmmm 0001 H 0 nnnnn ddddd","f":"T:FARR d:V n:V M:VE","class":"vfp","arm":"FMLA_asimdelem_R_SD","undef":["q=0 s=1","s=1 L=1"],"asm":["=> fmla {d}.{T}, {n}.{T}, {M:lane}"]},{"name":"fmul.e","pat":"0 q 0011111 s L M mmmm 1001 H 0 nnnnn ddddd","f":"T:FARR d:V n:V M:VE","class":"vfp","arm":"FMUL_asimdelem_R_SD","undef":["q=0 s=1","s=1 L=1"],"asm":["=> fmul {d}.{T}, {n}.{T}, {M:lane}"]},{"name":"ld1","pat":"0 q 0011000100000 0 oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS","class":"vmem","arm":"LD1_asisdlse_R1_1v LD1_asisdlse_R2_2v LD1_asisdlse_R3_3v LD1_asisdlse_R4_4v","where":"o=7,10,6,2","asm":["=> ld1 {t:list}, [{n}]"]},{"name":"st1","pat":"0 q 0011000000000 0 oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS","class":"vmem","arm":"ST1_asisdlse_R1_1v ST1_asisdlse_R2_2v ST1_asisdlse_R3_3v ST1_asisdlse_R4_4v","where":"o=7,10,6,2","asm":["=> st1 {t:list}, [{n}]"]},{"name":"ld1+","pat":"0 q 001100110 mmmmm oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS m:X","class":"vmem","arm":"LD1_asisdlsep_R1_r1 LD1_asisdlsep_I1_i1 LD1_asisdlsep_R2_r2 LD1_asisdlsep_I2_i2 LD1_asisdlsep_R3_r3 LD1_asisdlsep_I3_i3 LD1_asisdlsep_R4_r4 LD1_asisdlsep_I4_i4","where":"o=7,10,6,2","asm":["m=31 => ld1 {t:list}, [{n}], #{m:post}","m!=31 => ld1 {t:list}, [{n}], {m}"]},{"name":"st1+","pat":"0 q 001100100 mmmmm oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS m:X","class":"vmem","arm":"ST1_asisdlsep_R1_r1 ST1_asisdlsep_I1_i1 ST1_asisdlsep_R2_r2 ST1_asisdlsep_I2_i2 ST1_asisdlsep_R3_r3 ST1_asisdlsep_I3_i3 ST1_asisdlsep_R4_r4 ST1_asisdlsep_I4_i4","where":"o=7,10,6,2","asm":["m=31 => st1 {t:list}, [{n}], #{m:post}","m!=31 => st1 {t:list}, [{n}], {m}"]},{"name":"ld1r","pat":"0 q 001101010 00000 110 0 zz nnnnn ttttt","f":"T:ARR t:V n:XS","class":"vmem","arm":"LD1R_asisdlso_R1","asm":["=> ld1r {t:list}, [{n}]"]},{"name":"ld1r+","pat":"0 q 001101110 mmmmm 110 0 zz nnnnn ttttt","f":"T:ARR t:V n:XS m:X","class":"vmem","arm":"LD1R_asisdlsop_R1_i LD1R_asisdlsop_RX1_r","asm":["m=31 => ld1r {t:list}, [{n}], #{m:post}","m!=31 => ld1r {t:list}, [{n}], {m}"]}]},"wasm":{"wasm":true,"ops":[["00","unreachable","-","ctl"],["01","nop","-","ctl"],["02","block","bt","ctl"],["03","loop","bt","ctl"],["04","if","bt","ctl"],["05","else","-","ctl"],["0b","end","-","ctl"],["0c","br","l","ctl"],["0d","br_if","l","ctl"],["0e","br_table","lt","ctl"],["0f","return","-","ctl"],["10","call","f","ctl"],["11","call_indirect","ci","ctl"],["1a","drop","-","var"],["1b","select","-","var"],["1c","select","sel","var"],["20","local.get","loc","var"],["21","local.set","loc","var"],["22","local.tee","loc","var"],["23","global.get","glo","var"],["24","global.set","glo","var"],["25","table.get","tab","ref"],["26","table.set","tab","ref"],["28","i32.load","m2","mem"],["29","i64.load","m3","mem"],["2a","f32.load","m2","mem"],["2b","f64.load","m3","mem"],["2c","i32.load8_s","m0","mem"],["2d","i32.load8_u","m0","mem"],["2e","i32.load16_s","m1","mem"],["2f","i32.load16_u","m1","mem"],["30","i64.load8_s","m0","mem"],["31","i64.load8_u","m0","mem"],["32","i64.load16_s","m1","mem"],["33","i64.load16_u","m1","mem"],["34","i64.load32_s","m2","mem"],["35","i64.load32_u","m2","mem"],["36","i32.store","m2","mem"],["37","i64.store","m3","mem"],["38","f32.store","m2","mem"],["39","f64.store","m3","mem"],["3a","i32.store8","m0","mem"],["3b","i32.store16","m1","mem"],["3c","i64.store8","m0","mem"],["3d","i64.store16","m1","mem"],["3e","i64.store32","m2","mem"],["3f","memory.size","mem","mem"],["40","memory.grow","mem","mem"],["41","i32.const","i32","const"],["42","i64.const","i64","const"],["43","f32.const","f32","const"],["44","f64.const","f64","const"],["45","i32.eqz","-","cmp"],["46","i32.eq","-","cmp"],["47","i32.ne","-","cmp"],["48","i32.lt_s","-","cmp"],["49","i32.lt_u","-","cmp"],["4a","i32.gt_s","-","cmp"],["4b","i32.gt_u","-","cmp"],["4c","i32.le_s","-","cmp"],["4d","i32.le_u","-","cmp"],["4e","i32.ge_s","-","cmp"],["4f","i32.ge_u","-","cmp"],["50","i64.eqz","-","cmp"],["51","i64.eq","-","cmp"],["52","i64.ne","-","cmp"],["53","i64.lt_s","-","cmp"],["54","i64.lt_u","-","cmp"],["55","i64.gt_s","-","cmp"],["56","i64.gt_u","-","cmp"],["57","i64.le_s","-","cmp"],["58","i64.le_u","-","cmp"],["59","i64.ge_s","-","cmp"],["5a","i64.ge_u","-","cmp"],["5b","f32.eq","-","cmp"],["5c","f32.ne","-","cmp"],["5d","f32.lt","-","cmp"],["5e","f32.gt","-","cmp"],["5f","f32.le","-","cmp"],["60","f32.ge","-","cmp"],["61","f64.eq","-","cmp"],["62","f64.ne","-","cmp"],["63","f64.lt","-","cmp"],["64","f64.gt","-","cmp"],["65","f64.le","-","cmp"],["66","f64.ge","-","cmp"],["67","i32.clz","-","alu"],["68","i32.ctz","-","alu"],["69","i32.popcnt","-","alu"],["6a","i32.add","-","alu"],["6b","i32.sub","-","alu"],["6c","i32.mul","-","alu"],["6d","i32.div_s","-","alu"],["6e","i32.div_u","-","alu"],["6f","i32.rem_s","-","alu"],["70","i32.rem_u","-","alu"],["71","i32.and","-","alu"],["72","i32.or","-","alu"],["73","i32.xor","-","alu"],["74","i32.shl","-","alu"],["75","i32.shr_s","-","alu"],["76","i32.shr_u","-","alu"],["77","i32.rotl","-","alu"],["78","i32.rotr","-","alu"],["79","i64.clz","-","alu"],["7a","i64.ctz","-","alu"],["7b","i64.popcnt","-","alu"],["7c","i64.add","-","alu"],["7d","i64.sub","-","alu"],["7e","i64.mul","-","alu"],["7f","i64.div_s","-","alu"],["80","i64.div_u","-","alu"],["81","i64.rem_s","-","alu"],["82","i64.rem_u","-","alu"],["83","i64.and","-","alu"],["84","i64.or","-","alu"],["85","i64.xor","-","alu"],["86","i64.shl","-","alu"],["87","i64.shr_s","-","alu"],["88","i64.shr_u","-","alu"],["89","i64.rotl","-","alu"],["8a","i64.rotr","-","alu"],["8b","f32.abs","-","alu"],["8c","f32.neg","-","alu"],["8d","f32.ceil","-","alu"],["8e","f32.floor","-","alu"],["8f","f32.trunc","-","alu"],["90","f32.nearest","-","alu"],["91","f32.sqrt","-","alu"],["92","f32.add","-","alu"],["93","f32.sub","-","alu"],["94","f32.mul","-","alu"],["95","f32.div","-","alu"],["96","f32.min","-","alu"],["97","f32.max","-","alu"],["98","f32.copysign","-","alu"],["99","f64.abs","-","alu"],["9a","f64.neg","-","alu"],["9b","f64.ceil","-","alu"],["9c","f64.floor","-","alu"],["9d","f64.trunc","-","alu"],["9e","f64.nearest","-","alu"],["9f","f64.sqrt","-","alu"],["a0","f64.add","-","alu"],["a1","f64.sub","-","alu"],["a2","f64.mul","-","alu"],["a3","f64.div","-","alu"],["a4","f64.min","-","alu"],["a5","f64.max","-","alu"],["a6","f64.copysign","-","alu"],["a7","i32.wrap_i64","-","conv"],["a8","i32.trunc_f32_s","-","conv"],["a9","i32.trunc_f32_u","-","conv"],["aa","i32.trunc_f64_s","-","conv"],["ab","i32.trunc_f64_u","-","conv"],["ac","i64.extend_i32_s","-","conv"],["ad","i64.extend_i32_u","-","conv"],["ae","i64.trunc_f32_s","-","conv"],["af","i64.trunc_f32_u","-","conv"],["b0","i64.trunc_f64_s","-","conv"],["b1","i64.trunc_f64_u","-","conv"],["b2","f32.convert_i32_s","-","conv"],["b3","f32.convert_i32_u","-","conv"],["b4","f32.convert_i64_s","-","conv"],["b5","f32.convert_i64_u","-","conv"],["b6","f32.demote_f64","-","conv"],["b7","f64.convert_i32_s","-","conv"],["b8","f64.convert_i32_u","-","conv"],["b9","f64.convert_i64_s","-","conv"],["ba","f64.convert_i64_u","-","conv"],["bb","f64.promote_f32","-","conv"],["bc","i32.reinterpret_f32","-","conv"],["bd","i64.reinterpret_f64","-","conv"],["be","f32.reinterpret_i32","-","conv"],["bf","f64.reinterpret_i64","-","conv"],["c0","i32.extend8_s","-","conv"],["c1","i32.extend16_s","-","conv"],["c2","i64.extend8_s","-","conv"],["c3","i64.extend16_s","-","conv"],["c4","i64.extend32_s","-","conv"],["d0","ref.null","ht","ref"],["d1","ref.is_null","-","ref"],["d2","ref.func","f","ref"],["fc00","i32.trunc_sat_f32_s","-","conv"],["fc01","i32.trunc_sat_f32_u","-","conv"],["fc02","i32.trunc_sat_f64_s","-","conv"],["fc03","i32.trunc_sat_f64_u","-","conv"],["fc04","i64.trunc_sat_f32_s","-","conv"],["fc05","i64.trunc_sat_f32_u","-","conv"],["fc06","i64.trunc_sat_f64_s","-","conv"],["fc07","i64.trunc_sat_f64_u","-","conv"],["fc08","memory.init","dm","mem"],["fc09","data.drop","d","mem"],["fc0a","memory.copy","mm","mem"],["fc0b","memory.fill","mem","mem"],["fc0c","table.init","et","ref"],["fc0d","elem.drop","e","ref"],["fc0e","table.copy","tt","ref"],["fc0f","table.grow","tab","ref"],["fc10","table.size","tab","ref"],["fc11","table.fill","tab","ref"],["fd00","v128.load","m4","simd"],["fd0b","v128.store","m4","simd"],["fd0c","v128.const","v16","simd"],["fd0f","i8x16.splat","-","simd"],["fd13","f32x4.splat","-","simd"],["fd1b","i32x4.extract_lane","ln","simd"],["fd1f","f32x4.extract_lane","ln","vfp"],["fd23","i8x16.eq","-","simd"],["fd24","i8x16.ne","-","simd"],["fd25","i8x16.lt_s","-","simd"],["fd26","i8x16.lt_u","-","simd"],["fd27","i8x16.gt_s","-","simd"],["fd28","i8x16.gt_u","-","simd"],["fd29","i8x16.le_s","-","simd"],["fd2a","i8x16.le_u","-","simd"],["fd2b","i8x16.ge_s","-","simd"],["fd2c","i8x16.ge_u","-","simd"],["fd4d","v128.not","-","simd"],["fd4e","v128.and","-","simd"],["fd4f","v128.andnot","-","simd"],["fd50","v128.or","-","simd"],["fd51","v128.xor","-","simd"],["fd53","v128.any_true","-","simd"],["fd5c","v128.load32_zero","m2","simd"],["fd62","i8x16.popcnt","-","simd"],["fd63","i8x16.all_true","-","simd"],["fd64","i8x16.bitmask","-","simd"],["fd66","i8x16.narrow_i16x8_u","-","simd"],["fd67","f32x4.ceil","-","vfp"],["fd68","f32x4.floor","-","vfp"],["fd69","f32x4.trunc","-","vfp"],["fd6a","f32x4.nearest","-","vfp"],["fd85","i16x8.narrow_i32x4_s","-","simd"],["fd89","i16x8.extend_low_i8x16_u","-","simd"],["fda9","i32x4.extend_low_i16x8_u","-","simd"],["fde0","f32x4.abs","-","vfp"],["fde1","f32x4.neg","-","vfp"],["fde3","f32x4.sqrt","-","vfp"],["fde4","f32x4.add","-","vfp"],["fde5","f32x4.sub","-","vfp"],["fde6","f32x4.mul","-","vfp"],["fde7","f32x4.div","-","vfp"],["fde8","f32x4.min","-","vfp"],["fde9","f32x4.max","-","vfp"],["fdea","f32x4.pmin","-","vfp"],["fdeb","f32x4.pmax","-","vfp"],["fdf8","i32x4.trunc_sat_f32x4_s","-","simd"],["fdfa","f32x4.convert_i32x4_s","-","simd"],["fdfb","f32x4.convert_i32x4_u","-","simd"]],"imm":{"-":"nothing","bt":"block type: 0x40 (nothing printed), a value type (`(result i32)`), or a type index as a signed LEB128 (`(type 3)`, then the type's params and results as wasm-tools prints them)","l":"a label depth, unsigned LEB128: `$L<n>` when it names a block of the function, the bare depth when it names the function's body","lt":"a vector of label depths, then the default: each as for l, separated by spaces","f":"a function index, unsigned LEB128","ci":"a type index, then a table index, each unsigned LEB128: `(type 2)` for table 0, `1 (type 2)` for table 1","sel":"a vector of value types: `(result i32)`","loc":"a local index, unsigned LEB128","glo":"a global index, unsigned LEB128","tab":"a table index, unsigned LEB128; printed even when 0","m0":"a memory argument, natural alignment 2^0: the alignment's log2 and the offset, each unsigned LEB128. `offset=N` when not 0, `align=N` (bytes) when not natural","m1":"as m0, natural alignment 2^1","m2":"as m0, natural alignment 2^2","m3":"as m0, natural alignment 2^3","m4":"as m0, natural alignment 2^4 (a v128)","mem":"a memory index, unsigned LEB128; only 0 is in the subset, and it is not printed","i32":"a signed LEB128 of at most 5 bytes, printed in signed decimal","i64":"a signed LEB128 of at most 10 bytes, printed in signed decimal","f32":"4 bytes, little-endian: the shortest decimal that reads back as the same float, `inf`, `-inf`, `nan`, `nan:0x...`","f64":"8 bytes, little-endian, printed as f32 is","v16":"16 bytes, the vector's lanes little-endian: printed `f32x4` and four numbers when the next instruction is of class vfp, else `i32x4` and four 8-digit hex words, as wasm-tools prints it; read from any of the six shapes","ln":"a lane index, one byte","ht":"a heap type byte: 0x70 `func`, 0x6f `extern`","dm":"a data index, then a memory index (0, not printed)","d":"a data index, unsigned LEB128","mm":"two memory indices (0 0, not printed)","et":"an element index, then a table index: `table.init 0 3` prints the table first, as wasm-tools does","e":"an element index, unsigned LEB128","tt":"two table indices, destination first; printed both"}}};
const SAY = {"a64":[".float {a} => the number {a}, kept with the program",".word {a} => four bytes kept with the program",".inst {a} => an instruction the table has no spelling for","add {d}, {n}, {m}, {x=uxtb|sxtb} #{i} => {d} = {n} + the lowest byte of {m} × {i:pow2}","add {d}, {n}, {m}, {x=uxth|sxth} #{i} => {d} = {n} + the lowest two bytes of {m} × {i:pow2}","add {d}, {n}, {m}, {x=uxtb|sxtb} => {d} = {n} + the lowest byte of {m}","add {d}, {n}, {m}, {x=uxth|sxth} => {d} = {n} + the lowest two bytes of {m}","add {d}, {n}, {m}, {x=lsl|uxtx|sxtx|uxtw|sxtw} #{i} => {d} = {n} + {m} × {i:pow2}","add {d}, {n}, {m}, {x=lsr|asr} #{i} => {d} = {n} + {m} ÷ {i:pow2}","add {d}, {n}, {m}, {x} => {d} = {n} + {m}","add {d}, {n}, #{i}, lsl #12 => {d} = {n} + {i} × 4096","add {d}, {n}, #{i} => {d} = {n} + {i}","add {d}.{T}, {n}.{T}, {m}.{T} => {d} = {n} + {m}, {T:lanes}","add {d}, {n}, {m} => {d} = {n} + {m}","sub {d}, {n}, {m}, {x=uxtb|sxtb} #{i} => {d} = {n} − the lowest byte of {m} × {i:pow2}","sub {d}, {n}, {m}, {x=uxth|sxth} #{i} => {d} = {n} − the lowest two bytes of {m} × {i:pow2}","sub {d}, {n}, {m}, {x=uxtb|sxtb} => {d} = {n} − the lowest byte of {m}","sub {d}, {n}, {m}, {x=uxth|sxth} => {d} = {n} − the lowest two bytes of {m}","sub {d}, {n}, {m}, {x=lsl|uxtx|sxtx|uxtw|sxtw} #{i} => {d} = {n} − {m} × {i:pow2}","sub {d}, {n}, {m}, {x=lsr|asr} #{i} => {d} = {n} − {m} ÷ {i:pow2}","sub {d}, {n}, {m}, {x} => {d} = {n} − {m}","sub {d}, {n}, #{i}, lsl #12 => {d} = {n} − {i} × 4096","sub {d}, {n}, #{i} => {d} = {n} − {i}","sub {d}.{T}, {n}.{T}, {m}.{T} => {d} = {n} − {m}, {T:lanes}","sub {d}, {n}, {m} => {d} = {n} − {m}","subs {d}, {n}, {m}, {x} #{i} => {d} = {n} − ({m} shifted by {i}), and remember how the two compared","subs {d}, {n}, #{i}, lsl #12 => {d} = {n} − {i} × 4096, and remember how the two compared","subs {d}, {n}, #{i} => {d} = {n} − {i}, and remember how the two compared","subs {d}, {n}, {m} => {d} = {n} − {m}, and remember how the two compared","neg {d}, {m}, {x} #{i} => {d} = −({m} shifted by {i})","neg {d}, {m} => {d} = −{m}","negs {d}, {m}, {x} #{i} => {d} = −({m} shifted by {i}), and remember how it compares with 0","negs {d}, {m} => {d} = −{m}, and remember how it compares with 0","cmp {n}, {m}, {x} #{i} => compare {n} with {m} shifted by {i}","cmp {n}, #{i}, lsl #12 => compare {n} with {i} × 4096","cmp {n}, #{i} => compare {n} with {i}","cmp {n}, {m} => compare {n} with {m}","mul {d}, {n}, {m} => {d} = {n} × {m}","madd {d}, {n}, {m}, {a} => {d} = {a} + {n} × {m}","msub {d}, {n}, {m}, {a} => {d} = {a} − {n} × {m}","mneg {d}, {n}, {m} => {d} = −({n} × {m})","udiv {d}, {n}, {m} => {d} = {n} ÷ {m}, without the rest","sdiv {d}, {n}, {m} => {d} = {n} ÷ {m}, without the rest; either may be negative","mov {d}.{e}[{i}], {n} => put {n} in place {i} of {d}, counting from 0","ins {d}.{e}[{i}], {n} => put {n} in place {i} of {d}, counting from 0","mov {d}.{T}, {n}.{T} => {d} = {n}","mov {d}, #{i} => {d} = {i}","mov {d}, {n} => {d} = {n}","movz {d}, #{i}, lsl #{h} => {d} = {i} moved up {h} bits","movz {d}, #{i} => {d} = {i}","movn {d}, #{i}, lsl #{h} => {d} = {i} moved up {h} bits, every bit flipped","movn {d}, #{i} => {d} = {i} with every bit flipped","movk {d}, #{i}, lsl #{h} => put {i} into {d}, 16 bits from bit {h}, and keep the rest","movk {d}, #{i} => put {i} into the low 16 bits of {d}, and keep the rest","adr {d}, {l} => {d} = the address of {l}","and {d}.{T}, {n}.{T}, {m}.{T} => {d} = the bits set in both {n} and {m}","bic {d}.{T}, {n}.{T}, {m}.{T} => {d} = the bits of {n} that {m} does not have","orr {d}.{T}, {n}.{T}, {m}.{T} => {d} = the bits set in {n} or {m}","bit {d}.{T}, {n}.{T}, {m}.{T} => where {m} has a bit set, copy that bit of {n} into {d}","and {d}, {n}, {m}, {x} #{i} => {d} = the bits set in both {n} and {m} shifted by {i}","and {d}, {n}, #{m} => {d} = {n}, keeping only the bits in {m}","and {d}, {n}, {m} => {d} = the bits set in both {n} and {m}","ands {d}, {n}, {m}, {x} #{i} => {d} = the bits set in both {n} and {m} shifted by {i}, and remember if none were","ands {d}, {n}, #{m} => {d} = {n}, keeping only the bits in {m}, and remember if none were left","ands {d}, {n}, {m} => {d} = the bits set in both {n} and {m}, and remember if none were","tst {n}, {m}, {x} #{i} => does {n} share a set bit with {m} shifted by {i}? (`eq` means no)","tst {n}, #{m} => does {n} have any of the bits in {m}? (`eq` means no)","tst {n}, {m} => does {n} share a set bit with {m}? (`eq` means no)","orr {d}, {n}, {m}, {x} #{i} => {d} = the bits set in {n} or in {m} shifted by {i}","orr {d}, {n}, #{m} => {d} = {n} with the bits in {m} switched on","orr {d}, {n}, {m} => {d} = the bits set in {n} or {m}","orn {d}, {n}, {m}, {x} #{i} => {d} = the bits set in {n}, or not set in {m} shifted by {i}","orn {d}, {n}, {m} => {d} = the bits set in {n}, or not set in {m}","eor {d}, {n}, {m}, {x} #{i} => {d} = the bits where {n} and {m} shifted by {i} differ","eor {d}, {n}, #{m} => {d} = {n} with the bits in {m} flipped","eor {d}, {n}, {m} => {d} = the bits where {n} and {m} differ","mvn {d}, {m}, {x} #{i} => {d} = {m} shifted by {i}, every bit flipped","mvn {d}, {m} => {d} = {m} with every bit flipped","lsl {d}, {n}, #{i} => {d} = {n} × {i:pow2}","lsl {d}, {n}, {m} => {d} = {n} doubled {m} times","lsr {d}, {n}, #{i} => {d} = {n} ÷ {i:pow2}, rounded down","lsr {d}, {n}, {m} => {d} = {n} halved {m} times, rounded down","asr {d}, {n}, #{i} => {d} = {n} ÷ {i:pow2}, rounded down; {n} may be negative","asr {d}, {n}, {m} => {d} = {n} halved {m} times, rounded down; {n} may be negative","{o=lslv|lsrv|asrv} {d}, {n}, {m} => {d} = {n} shifted by {m} bits","uxtb {d}, {n} => {d} = the lowest byte of {n}","uxth {d}, {n} => {d} = the lowest two bytes of {n}","sxtb {d}, {n} => {d} = the lowest byte of {n}, as a number from −128 to 127","sxth {d}, {n} => {d} = the lowest two bytes of {n}, as a number that may be negative","sxtw {d}, {n} => {d} = {n}, as a number that may be negative","ubfx {d}, {n}, #{l}, #{w} => {d} = {w} bits of {n}, from bit {l}","sbfx {d}, {n}, #{l}, #{w} => {d} = {w} bits of {n}, from bit {l}, as a number that may be negative","ubfiz {d}, {n}, #{l}, #{w} => {d} = the lowest {w} bits of {n}, × {l:pow2}","sbfiz {d}, {n}, #{l}, #{w} => {d} = the lowest {w} bits of {n}, as a number that may be negative, × {l:pow2}","{o=ubfm|sbfm} {d}, {n}, #{r}, #{k} => {d} = a run of bits of {n}, moved","csel {d}, {n}, {m}, {c} => {d} = {n} if {c:cond}, else {m}","csinc {d}, {n}, {m}, {c} => {d} = {n} if {c:cond}, else {m} + 1","csinv {d}, {n}, {m}, {c} => {d} = {n} if {c:cond}, else {m} with every bit flipped","csneg {d}, {n}, {m}, {c} => {d} = {n} if {c:cond}, else −{m}","cset {d}, {c} => {d} = 1 if {c:cond}, else 0","csetm {d}, {c} => {d} = all ones if {c:cond}, else 0","cinc {d}, {n}, {c} => {d} = {n} + 1 if {c:cond}, else {n}","cinv {d}, {n}, {c} => {d} = {n} with every bit flipped if {c:cond}, else {n}","cneg {d}, {n}, {c} => {d} = −{n} if {c:cond}, else {n}","b.{c} {l} => go to {l} if {c:cond}","b {l} => go to {l}","bl {l} => run the function at {l}, then come back here","cbz {t}, {l} => go to {l} if {t} is 0","cbnz {t}, {l} => go to {l} if {t} is not 0","tbz {t}, #{b}, {l} => go to {l} if bit {b} of {t} is off","tbnz {t}, #{b}, {l} => go to {l} if bit {b} of {t} is on","ret {n} => go back to the address in {n}","ret => done: go back to whoever asked","svc #{i} => ask the operating system for something; x8 says what","{o=ldr|ldur} {t}, [{n}] => {t} = the {t:bytes} bytes at {n}","{o=ldr|ldur} {t}, [{n}, #{i}] => {t} = the {t:bytes} bytes at {n} + {i}","ldr {t}, [{n}], #{i} => {t} = the {t:bytes} bytes at {n}, then {n} moves on by {i}","ldr {t}, [{n}, #{i}]! => {n} moves on by {i}, then {t} = the {t:bytes} bytes at {n}","ldr {t}, [{n}, {m}, {x} #{s}] => {t} = the {t:bytes} bytes at {n} + {m} × {s:pow2}","ldr {t}, [{n}, {m}, {x}] => {t} = the {t:bytes} bytes at {n} + {m}","ldr {t}, [{n}, {m}] => {t} = the {t:bytes} bytes at {n} + {m}","{o=ldrb|ldurb} {t}, [{n}] => {t} = the byte at {n}","{o=ldrb|ldurb} {t}, [{n}, #{i}] => {t} = the byte at {n} + {i}","ldrb {t}, [{n}], #{i} => {t} = the byte at {n}, then {n} moves on by {i}","ldrb {t}, [{n}, #{i}]! => {n} moves on by {i}, then {t} = the byte at {n}","ldrb {t}, [{n}, {m}, {x} #0] => {t} = the byte at {n} + {m}","ldrb {t}, [{n}, {m}, {x}] => {t} = the byte at {n} + {m}","ldrb {t}, [{n}, {m}] => {t} = the byte at {n} + {m}","ldrh {t}, [{n}] => {t} = the two bytes at {n}","ldrh {t}, [{n}, #{i}] => {t} = the two bytes at {n} + {i}","ldrsw {t}, [{n}] => {t} = the four bytes at {n}, as a number that may be negative","ldrsw {t}, [{n}, #{i}] => {t} = the four bytes at {n} + {i}, as a number that may be negative","{o=str|stur} {t}, [{n}] => save {t} at {n} ({t:bytes} bytes)","{o=str|stur} {t}, [{n}, #{i}] => save {t} at {n} + {i} ({t:bytes} bytes)","str {t}, [{n}], #{i} => save {t} at {n}, then {n} moves on by {i}","str {t}, [{n}, #{i}]! => {n} moves on by {i}, then save {t} at {n}","str {t}, [{n}, {m}, {x} #{s}] => save {t} at {n} + {m} × {s:pow2}","str {t}, [{n}, {m}, {x}] => save {t} at {n} + {m}","str {t}, [{n}, {m}] => save {t} at {n} + {m}","{o=strb|sturb} {t}, [{n}] => save the lowest byte of {t} at {n}","{o=strb|sturb} {t}, [{n}, #{i}] => save the lowest byte of {t} at {n} + {i}","strb {t}, [{n}], #{i} => save the lowest byte of {t} at {n}, then {n} moves on by {i}","strb {t}, [{n}, #{i}]! => {n} moves on by {i}, then save the lowest byte of {t} at {n}","strb {t}, [{n}, {m}, {x} #0] => save the lowest byte of {t} at {n} + {m}","strb {t}, [{n}, {m}, {x}] => save the lowest byte of {t} at {n} + {m}","strb {t}, [{n}, {m}] => save the lowest byte of {t} at {n} + {m}","strh {t}, [{n}] => save the lowest two bytes of {t} at {n}","strh {t}, [{n}, #{i}] => save the lowest two bytes of {t} at {n} + {i}","ldp {t}, {a}, [{n}] => {t} and {a} = the next two {t:bytes}-byte values at {n}","ldp {t}, {a}, [{n}, #{i}] => {t} and {a} = the two {t:bytes}-byte values at {n} + {i}","ldp {t}, {a}, [{n}], #{i} => {t} and {a} = the two {t:bytes}-byte values at {n}, then {n} moves on by {i}","ldp {t}, {a}, [{n}, #{i}]! => {n} moves on by {i}, then {t} and {a} = the two {t:bytes}-byte values at {n}","stp {t}, {a}, [{n}] => save {t} and {a} at {n}, one after the other","stp {t}, {a}, [{n}, #{i}] => save {t} and {a} at {n} + {i}, one after the other","stp {t}, {a}, [{n}], #{i} => save {t} and {a} at {n}, then {n} moves on by {i}","stp {t}, {a}, [{n}, #{i}]! => {n} moves on by {i}, then save {t} and {a} at {n}","ld1 {t}, [{n}] => {t:list} = the bytes at {n}","ld1 {t}, [{n}], #{i} => {t:list} = the next {i} bytes at {n}, then {n} moves on by {i}","ld1 {t}, [{n}], {m} => {t:list} = the bytes at {n}, then {n} moves on by {m}","ld1r {t}, [{n}] => {t:list} = the one value at {n}, copied into every place","ld1r {t}, [{n}], #{i} => {t:list} = the one value at {n}, copied into every place, then {n} moves on by {i}","ld1r {t}, [{n}], {m} => {t:list} = the one value at {n}, copied into every place, then {n} moves on by {m}","st1 {t}, [{n}] => save {t:list} at {n}","st1 {t}, [{n}], #{i} => save {t:list} at {n}, then {n} moves on by {i}","st1 {t}, [{n}], {m} => save {t:list} at {n}, then {n} moves on by {m}","dup {d}.{T}, {n}.{e}[{i}] => {d} = the number in place {i} of {n}, copied into every place","dup {d}.{T}, {n} => {d} = {n}, copied into every place","movi {d}.{T}, #{i}, lsl #{h} => {d} = {i} moved up {h} bits, in every place","movi {d}.{T}, #{i} => {d} = {i} in every place","fmov {d}.{T}, #{i} => {d} = {i} in every place","shl {d}.{T}, {n}.{T}, #{i} => {d} = {n} × {i:pow2}, {T:lanes}","{o=uxtl|uxtl2} {d}.{T}, {n}.{u} => {d} = {n}, each number given twice the room ({T:lanes})","{o=ushll|ushll2} {d}.{T}, {n}.{u}, #{i} => {d} = {n} × {i:pow2}, each number given twice the room ({T:lanes})","{o=sqxtun|sqxtun2} {d}.{T}, {n}.{u} => {d} = {n} in half the room: below 0 becomes 0, too big becomes the biggest that fits","{o=uqxtn|uqxtn2} {d}.{T}, {n}.{u} => {d} = {n} in half the room: too big becomes the biggest that fits","cmeq {d}.{T}, {n}.{T}, #0 => {d} = all ones where {n} is 0, {T:lanes}","cmeq {d}.{T}, {n}.{T}, {m}.{T} => {d} = all ones where {n} equals {m}, {T:lanes}","cmge {d}.{T}, {n}.{T}, #0 => {d} = all ones where {n} is 0 or more, {T:lanes}","cmge {d}.{T}, {n}.{T}, {m}.{T} => {d} = all ones where {n} is {m} or more, {T:lanes}","fcmlt {d}.{T}, {n}.{T}, #0.0 => {d} = all ones where {n} is below 0, {T:lanes}","{o=abs|fabs} {d}.{T}, {n}.{T} => {d} = {n} without its minus sign, {T:lanes}","fadd {d}.{T}, {n}.{T}, {m}.{T} => {d} = {n} + {m}, {T:lanes}","fsub {d}.{T}, {n}.{T}, {m}.{T} => {d} = {n} − {m}, {T:lanes}","fmul {d}.{T}, {n}.{T}, {m}.{e}[{i}] => {d} = {n} × the number in place {i} of {m}, {T:lanes}","fmul {d}.{T}, {n}.{T}, {m}.{T} => {d} = {n} × {m}, {T:lanes}","fdiv {d}.{T}, {n}.{T}, {m}.{T} => {d} = {n} ÷ {m}, {T:lanes}","fmax {d}.{T}, {n}.{T}, {m}.{T} => {d} = the larger of {n} and {m}, {T:lanes}","fmla {d}.{T}, {n}.{T}, {m}.{e}[{i}] => {d} = {d} + {n} × the number in place {i} of {m}, {T:lanes}","fmla {d}.{T}, {n}.{T}, {m}.{T} => {d} = {d} + {n} × {m}, {T:lanes}","fmls {d}.{T}, {n}.{T}, {m}.{T} => {d} = {d} − {n} × {m}, {T:lanes}","fsqrt {d}.{T}, {n}.{T} => {d} = the square root of {n}, {T:lanes}","frintn {d}.{T}, {n}.{T} => {d} = {n}, rounded, {T:lanes}","fcvtzs {d}.{T}, {n}.{T} => {d} = {n} as whole numbers, decimals cut off, {T:lanes}","ucvtf {d}.{T}, {n}.{T} => {d} = {n} as numbers with a decimal point, {T:lanes}","{o=fcvtl|fcvtl2} {d}.{T}, {n}.{u} => {d} = {n}, with more digits ({T:lanes})","{o=fcvtn|fcvtn2} {d}.{T}, {n}.{u} => {d} = {n}, with fewer digits"],"wasm":["(module => a program: everything from here to its closing bracket","(type (func)) => a shape of function: nothing goes in, nothing comes out","(type… => a shape of function: what goes in, what comes out","(import… => something the page has to lend the program","(memory {a}) => the program's memory: {a:pages}","(memory {a} {b}) => the program's memory: {a:pages}, never more than {b:pages}","(memory… => the program's memory","(table… => a list of functions that can be run by number","(global… => a value every function can reach","(export… => what the page can use, and its name","(start… => the function that runs first","(elem… => fills in the list of functions","(data… => bytes the memory starts with","(func… => a function","(local… => boxes of its own, to keep values in","(@custom… => a note for tools; it never runs","(@datacount) => how many stretches of starting bytes there are","(@raw… => bytes the table cannot read","\"… => more of the bytes above",") => the end of it","unreachable => stop with an error","nop => do nothing","block {a}… => a stretch of lines; a jump to {a} leaves it","block… => a stretch of lines","loop {a}… => a loop starts; a jump to {a} comes back here","loop… => a loop starts","if… => take the top one: if it is not 0, do the next lines","else => otherwise","end => the end of that stretch","br {a} => go to {a}","br_if {a} => take the top one: if it is not 0, go to {a}","br_table… => take the top one and go to the place it numbers","return => leave the function","call {a} => run function {a}: it takes its inputs off the pile and puts its results on","call_indirect… => take the top one and run the function it numbers","drop => throw the top one away","select… => take three: keep the first if the third is not 0, else the second","local.get {a} => put {a:box} on the pile","local.set {a} => move the top one into {a:box}","local.tee {a} => copy the top one into {a:box}","global.get {a} => put shared value {a} on the pile","global.set {a} => move the top one into shared value {a}","table.get {a} => take a number and put that entry of list {a} on the pile","table.set {a} => take a number and an entry, and put the entry in list {a}","{t}.load8{s=_s|_u} offset={o}… => take an address, put the byte at it + {o} on the pile","{t}.load8{s=_s|_u}… => take an address, put the byte there on the pile","{t}.load16{s=_s|_u} offset={o}… => take an address, put the 2 bytes at it + {o} on the pile","{t}.load16{s=_s|_u}… => take an address, put the 2 bytes there on the pile","{t}.load32{s=_s|_u|_zero} offset={o}… => take an address, put the 4 bytes at it + {o} on the pile","{t}.load32{s=_s|_u|_zero}… => take an address, put the 4 bytes there on the pile","{t=i32|f32}.load offset={o}… => take an address, put the 4 bytes at it + {o} on the pile","{t=i32|f32}.load… => take an address, put the 4 bytes there on the pile","{t=i64|f64}.load offset={o}… => take an address, put the 8 bytes at it + {o} on the pile","{t=i64|f64}.load… => take an address, put the 8 bytes there on the pile","v128.load offset={o}… => take an address, put the 16 bytes at it + {o} on the pile","v128.load… => take an address, put the 16 bytes there on the pile","{t}.store8 offset={o}… => take an address and a value, save its lowest byte at the address + {o}","{t}.store8… => take an address and a value, save its lowest byte there","{t}.store16 offset={o}… => take an address and a value, save its lowest 2 bytes at the address + {o}","{t}.store16… => take an address and a value, save its lowest 2 bytes there","{t}.store32 offset={o}… => take an address and a value, save its lowest 4 bytes at the address + {o}","{t}.store32… => take an address and a value, save its lowest 4 bytes there","{t}.store offset={o}… => take an address and a value, save the value at the address + {o}","{t}.store… => take an address and a value, save the value there","memory.size => put the memory's size in pages of 64 KB on the pile","memory.grow => take a number and add that many pages of memory","memory.init {a} => copy bytes from starting data {a} into memory","data.drop {a} => forget starting data {a}","memory.copy => take where to, where from and how many: copy that many bytes","memory.fill => take where, a byte and how many: write that byte that many times","table.init… => copy entries from a starting list into a list","elem.drop {a} => forget starting list {a}","table.copy… => copy entries from one list to another","table.grow {a} => make list {a} longer","table.size {a} => put the length of list {a} on the pile","table.fill {a} => write one entry many times into list {a}","ref.null {a} => put \"no {a}\" on the pile","ref.is_null => 1 if the top one is empty, else 0","ref.func {a} => put function {a} itself on the pile","v128.const f32x4 {a} {b} {c} {d} => put four numbers on the pile: {a}, {b}, {c}, {d}","v128.const… => put 16 bytes on the pile","{t}.const {a} => put {a} on the pile","f32x4.splat => copy the top one four times","f32x4.extract_lane {a} => take four numbers, keep number {a} (counting from 0)","f32x4.add => add the top two, four numbers at once","f32x4.sub => subtract the top from the one below, four numbers at once","f32x4.mul => multiply the top two, four numbers at once","f32x4.div => divide the one below by the top, four numbers at once","{t=f32x4}.{o=min|pmin} => keep the smaller of the top two, four numbers at once","{t=f32x4}.{o=max|pmax} => keep the larger of the top two, four numbers at once","f32x4.abs => drop the minus signs, four numbers at once","f32x4.neg => flip the signs, four numbers at once","f32x4.sqrt => square roots, four at once","f32x4.nearest => round to whole numbers, four at once","f32x4.floor => round down, four numbers at once","f32x4.ceil => round up, four numbers at once","f32x4.trunc => cut off the decimals, four numbers at once","f32x4.convert_i32x4{s=_s|_u} => write four whole numbers as numbers with a decimal point","i32x4.trunc_sat_f32x4{s=_s|_u} => write four numbers as whole numbers","i16x8.extend_low_i8x16_u => give the first 8 bytes twice the room each","i32x4.extend_low_i16x8_u => give the first 4 numbers twice the room each","i16x8.narrow_i32x4_s => pack into half the room; what does not fit becomes the nearest that does","i8x16.narrow_i16x8_u => pack into bytes: below 0 becomes 0, above 255 becomes 255","i32x4.extract_lane {a} => take 16 bytes, keep 4 of them: group {a} (counting from 0)","i8x16.splat => copy the top byte 16 times","i8x16.bitmask => put one bit per byte on the pile: the top bit of each of the 16","i8x16.popcnt => count the set bits in each of the 16 bytes","i8x16.all_true => 1 if none of the 16 bytes is 0, else 0","i8x16.eq => compare 16 pairs of bytes: all ones where they are equal","i8x16.ne => compare 16 pairs of bytes: all ones where they differ","i8x16.lt{s=_s|_u} => compare 16 pairs of bytes: all ones where the one below is smaller","i8x16.gt{s=_s|_u} => compare 16 pairs of bytes: all ones where the one below is larger","i8x16.le{s=_s|_u} => compare 16 pairs of bytes: all ones where the one below is not larger","i8x16.ge{s=_s|_u} => compare 16 pairs of bytes: all ones where the one below is not smaller","v128.not => flip every bit","v128.and => keep the bits set in both of the top two","v128.andnot => keep the bits of the one below that the top does not have","v128.or => keep the bits set in either of the top two","v128.xor => keep the bits where the top two differ","v128.any_true => 1 if any bit is set, else 0","{t}.eqz => 1 if the top one is 0, else 0","{t}.eq => 1 if the top two are equal, else 0","{t}.ne => 1 if the top two differ, else 0","{t}.{o=lt|lt_s|lt_u} => 1 if the one below is smaller than the top, else 0","{t}.{o=gt|gt_s|gt_u} => 1 if the one below is larger than the top, else 0","{t}.{o=le|le_s|le_u} => 1 if the one below is not larger than the top, else 0","{t}.{o=ge|ge_s|ge_u} => 1 if the one below is not smaller than the top, else 0","{t}.add => add the top two","{t}.sub => subtract the top from the one below","{t}.mul => multiply the top two","{t}.{o=div|div_s|div_u} => divide the one below by the top","{t}.{o=rem_s|rem_u} => what is left over when the one below is divided by the top","{t}.and => keep the bits set in both of the top two","{t}.or => keep the bits set in either of the top two","{t}.xor => keep the bits where the top two differ","{t}.shl => double the one below, as many times as the top says","{t}.{o=shr_s|shr_u} => halve the one below, as many times as the top says","{t}.{o=rotl|rotr} => turn the bits of the one below around, as far as the top says","{t}.clz => count the zeros in front of the first set bit","{t}.ctz => count the zeros after the last set bit","{t}.popcnt => count the set bits","{t}.abs => drop the minus sign","{t}.neg => flip the sign","{t}.sqrt => take the square root","{t}.ceil => round up","{t}.floor => round down","{t}.trunc => cut off the decimals","{t}.nearest => round to a whole number","{t}.min => keep the smaller of the top two","{t}.max => keep the larger of the top two","{t}.copysign => give the one below the sign of the top one","i32.wrap_i64 => keep the low half of a 64-bit number","i64.extend_i32{s=_s|_u} => give a 32-bit number 64 bits","{t}.extend8_s => read the lowest byte as a number that may be negative","{t}.extend16_s => read the lowest 2 bytes as a number that may be negative","{t}.extend32_s => read the lowest 4 bytes as a number that may be negative","{t=i32|i64}.trunc_{a} => cut off the decimals and write it as a whole number","{t}.convert_{a} => write a whole number as one with a decimal point","f32.demote_f64 => keep fewer digits","f64.promote_f32 => make room for more digits","{t}.reinterpret_{a} => read the same bytes as another kind of number"]};
/* ilk-mc:table:end */

  // ---------------------------------------------------------------------------------------------- operands
  // The filters of a64.toml's templates, by the same names as mclist.py's FILTERS, for canonical text only: a lenient
  // reader with good errors is `ilk fmt`'s job. Each is [pattern, fields -> text (null: no text), text -> fields].
  const COND = 'eq ne cs cc mi pl vs vc hi ls ge lt gt le al nv'.split(' ');
  const EXT = 'uxtb uxth uxtw uxtx sxtb sxth sxtw sxtx'.split(' ');
  const SHIFT = 'lsl lsr asr ror'.split(' ');
  const COUNT = { 7: 1, 10: 2, 6: 3, 2: 4 };          // ld1/st1 opcode -> how many registers
  const REG31 = { X: 'xzr', XS: 'sp', W: 'wzr', WS: 'wsp' };
  const TARGET = { B26: 26, B19: 19, B14: 14, ADR: 21 };
  const KIND_BITS = { ARR: 'qz', FARR: 'qs', Q: 'q', QL: 'q', VE: 'MmHL', ADR: 'il', B26: 'i', B19: 'i', B14: 'i' };
  const hex8 = (w) => (w >>> 0).toString(16).padStart(8, '0');
  const sext = (v, n) => (v >= 2 ** (n - 1) ? v - 2 ** n : v);
  const mod = (v, n) => ((v % 2 ** n) + 2 ** n) % 2 ** n;
  const no = (s) => { throw new Error('cannot read `' + s + '`'); };
  const int = (s) => (/^-?(0x[0-9a-f]+|[0-9]+)$/.test(s) ? Number(s.replace('-', '')) * (s[0] === '-' ? -1 : 1) : no(s));
  const pick = (list, s) => { const i = list.indexOf(s); return i < 0 ? no(s) : i; };

  const reg = (kind, n) => (n === 31 && REG31[kind] ? REG31[kind] : kind[0].toLowerCase() + n);
  const readReg = (kind, s) => { for (let n = 0; n < 32; n++) if (reg(kind, n) === s) return n; return no(s); };
  const arr = (q, sz) => ((8 << q) >> sz) + 'bhsd'[sz];
  const readArr = (s) => { for (const q of [0, 1]) for (let z = 0; z < 4; z++) if (arr(q, z) === s) return { q, size: z }; return no(s); };
  const imm5 = (i) => { if (!(i & 15)) return null; const sz = 31 - Math.clz32(i & -i); return [sz, i >> (sz + 1)]; };
  const shlSize = (i) => (i >> 3 ? 31 - Math.clz32(i >> 3) : -1);
  const elShape = (v) => { const f = imm5(v.i); return f && (f[0] < 3 || v.q) ? arr(v.q, f[0]) : null; };
  const elKind = (v) => ((v.i & 15) === 8 ? 'X' : 'W');
  const fp8 = (i) => { const x = (i >> 7 ? -1 : 1) * (16 + (i & 15)) / 16 * 2 ** (((((i >> 6) & 1) ^ 1) << 2 | ((i >> 4) & 3)) - 3); return Number.isInteger(x) ? x + '.0' : String(x); };
  function mask64(N, r, k) {          // Arm's DecodeBitMasks, 64 bits; null when reserved or when r has bits Arm ignores
    const x = N << 6 | (~k & 63), es = x ? 1 << (31 - Math.clz32(x)) : 0;
    if (es < 2 || (k & (es - 1)) === es - 1 || r >= es) return null;
    const E = BigInt(es), R = BigInt(r), full = (1n << E) - 1n;
    let e = (1n << BigInt((k & (es - 1)) + 1)) - 1n, out = 0n;
    e = (e >> R | e << (E - R)) & full;
    for (let j = 0n; j < 64n; j += E) out |= e << j;
    return out;
  }
  let masks = null;
  function readMask(s) {
    if (!masks) {
      masks = new Map();
      for (let N = 0; N < 2; N++) for (let r = 0; r < 64; r++) for (let k = 0; k < 64; k++) { const m = mask64(N, r, k); if (m !== null) masks.set('0x' + m.toString(16), { N, r, k }); }
    }
    return masks.get(s) || no(s);
  }
  const isX = (e, v) => ('F' in e.pos ? v.F > 0 : Object.values(e.kinds)[0][0] === 'X');      // the entry's registers: x or w
  const bitsOf = (e, v) => (isX(e, v) ? 64 : 32);
  const maskText = (v, e) => { const m = mask64(v.N || 0, v.r, v.k); return m === null ? null : '0x' + (isX(e, v) ? m : m & 0xffffffffn).toString(16); };
  function onePiece(x, n) {           // can one movz or movn make it?
    const all = (1n << BigInt(n)) - 1n;
    for (const y of [x, x ^ all]) for (let h = 0n; h < BigInt(n); h += 16n) if ((y >> h) << h === y && y >> h < 65536n) return true;
    return false;
  }
  function readMaskOf(s, v, e) {
    let x = BigInt(s);
    if (!isX(e, v)) x |= x << 32n;
    const f = readMask('0x' + x.toString(16));
    return 'N' in e.pos ? { ...f } : { r: f.r, k: f.k };
  }
  const scale = (e, v) => ('F' in e.pos ? (v.F ? 8 : 4) : 1);
  const big = (s) => (s[0] === '-' ? -BigInt(s.slice(1)) : BigInt(s));
  const wide = (v) => BigInt(v.i) << BigInt(16 * v.h);
  function readWide(x) { for (let h = 0n; h < 4n; h++) { const u = x >> 16n * h; if (u << 16n * h === x && u < 65536n) return { i: Number(u), h: Number(h) }; } return no(x); }
  const post = (v) => ('o' in v ? (COUNT[v.o] * 8) << v.q : 1 << v.z);
  const num = '([^\\s,\\[\\]!]+)', word = '([^\\s,.\\[\\]!]+)';
  const FILTERS = {
    dec: [num, (v, l) => String(v[l]), (s, v, l) => ({ [l]: int(s) })],
    amount: [num, (v, l) => String(v[l]), (s, v, l) => ({ [l]: int(s) })],
    imm12: [num, (v) => (v.h ? null : String(v.i)), (s) => ({ i: int(s), h: 0 })],
    wide: [num, (v) => (v.h ? '0x' + wide(v).toString(16) : String(v.i)), (s) => readWide(BigInt(s))],
    notwide: [num, (v, l, c, e) => (v.h ? '0x' + (wide(v) ^ (1n << BigInt(bitsOf(e, v))) - 1n).toString(16) : String(-1 - v.i)),
      (s, v, l, c, e) => { const all = (1n << BigInt(bitsOf(e, v))) - 1n; return readWide((big(s) & all) ^ all); }],
    mask: [num, (v, l, c, e) => maskText(v, e), (s, v, l, c, e) => readMaskOf(s, v, e)],
    maskmov: [num, (v, l, c, e) => { const s = maskText(v, e); return s === null || (v.d !== 31 && onePiece(BigInt(s), bitsOf(e, v))) ? null : s; },
      (s, v, l, c, e) => (/^0x/.test(s) && (v.d === 31 || !onePiece(BigInt(s), bitsOf(e, v))) ? readMaskOf(s, v, e) : no(s))],
    left: [num, (v, l, c, e) => String(bitsOf(e, v) - 1 - v.k), (s, v, l, c, e) => ({ k: bitsOf(e, v) - 1 - int(s) })],
    lsb: [num, (v, l, c, e) => String(bitsOf(e, v) - v.r), (s, v, l, c, e) => ({ r: bitsOf(e, v) - int(s) })],
    x2: [num, (v, l) => String(2 * v[l]), (s, v, l) => ({ [l]: int(s) / 2 })],
    x4: [num, (v, l) => String(4 * v[l]), (s, v, l) => ({ [l]: int(s) / 4 })],
    scaled: [num, (v, l, c, e) => String(scale(e, v) * (e.kinds[l] === 'S' ? sext(v[l], e.pos[l].length) : v[l])), (s, v, l, c, e) => ({ [l]: mod(int(s) / scale(e, v), e.pos[l].length) })],
    unscaled: [num, () => null, no],  // never canonical: `ldur` is
    log2: [num, (v) => (v.F ? '3' : '2'), (s, v) => (s === (v.F ? '3' : '2') ? {} : no(s))],
    bitreg: [word, (v, l) => reg(v.b > 31 ? 'X' : 'W', v[l]), (s, v, l) => ({ [l]: readReg(s[0] === 'w' ? 'W' : 'X', s) })],
    bit: [num, (v, l) => String(v[l]), (s, v, l) => ({ [l]: int(s) })],
    plus1: [num, (v) => String(v.k + 1), (s) => ({ k: int(s) - 1 })],
    width: [num, (v) => (v.k >= v.r ? String(v.k - v.r + 1) : null), (s, v) => ({ k: v.r + int(s) - 1 })],
    x8: [num, (v, l, c, e) => String(8 * (e.kinds[l] === 'S' ? sext(v[l], e.pos[l].length) : v[l])), (s, v, l, c, e) => ({ [l]: mod(int(s) / 8, e.pos[l].length) })],
    x16: [num, (v, l) => String(16 * v[l]), (s, v, l) => ({ [l]: int(s) / 16 })],
    fp8: [num, (v) => fp8(v.i), (s) => { for (let i = 0; i < 256; i++) if (fp8(i) === s) return { i }; return no(s); }],
    shift: [word, (v, l) => SHIFT[v[l]], (s, v, l) => ({ [l]: pick(SHIFT, s) })],
    extx: [word, (v, l) => ((v[l] & 3) === 3 ? EXT[v[l]] : null), (s, v, l) => ({ [l]: s.endsWith('x') ? pick(EXT, s) : no(s) })],
    extw: [word, (v, l) => ((v[l] & 3) !== 3 ? EXT[v[l]] : null), (s, v, l) => ({ [l]: s.endsWith('x') ? no(s) : pick(EXT, s) })],
    inv: [word, (v, l) => COND[v[l] ^ 1], (s, v, l) => ({ [l]: pick(COND, s) ^ 1 })],
    w: [word, (v, l) => reg('W', v[l]), (s, v, l) => ({ [l]: readReg('W', s) })],
    wx: [word, (v, l) => reg(elKind(v), v[l]), (s, v, l) => ({ [l]: readReg(elKind(v), s) })],
    b: [word, (v) => arr(v.q, 0), (s) => ({ q: pick(['8b', '16b'], s) })],
    s: [word, (v) => arr(v.q, 2), (s) => ({ q: pick(['2s', '4s'], s) })],
    shT: [word, (v) => { const z = shlSize(v.i); return z >= 0 && (z < 3 || v.q) ? arr(v.q, z) : null; }, readArr],
    shl: [num, (v) => String(v.i - (8 << shlSize(v.i))), (s, v) => ({ i: (8 << v.size) + int(s) })],
    dupT: [word, (v) => (imm5(v.i) && imm5(v.i)[1] === 0 ? elShape(v) : null), (s) => { const a = readArr(s); return { q: a.q, i: 1 << a.size }; }],
    elT: [word, elShape, readArr],
    el: [word, (v) => (imm5(v.i) ? 'bhsd'[imm5(v.i)[0]] : null), (s) => ({ size: pick([...'bhsd'], s) })],
    idx: [word, (v) => String(imm5(v.i)[1]), (s, v) => ({ i: (int(s) * 2 + 1) << v.size })],
    lane: ['([^\\s,\\[\\]]+\\[[0-9]\\])', (v) => 'v' + (v.M << 4 | v.m) + (v.s ? '.d[' + v.H : '.s[' + (v.H << 1 | v.L)) + ']',
      (s, v) => { const m = /^v([0-9]+)\.([sd])\[([0-3])\]$/.exec(s) || no(s), r = Number(m[1]), i = Number(m[3]); return { M: r >> 4, m: r & 15, H: v.s ? i : i >> 1, L: v.s ? 0 : i & 1 }; }],
    list: ['(\\{[^{}]*\\})', (v) => { const n = 'o' in v ? COUNT[v.o] : 1, t = arr(v.q, v.z); return '{v' + v.t + '.' + t + (n > 1 ? '-v' + (v.t + n - 1) % 32 + '.' + t : '') + '}'; },
      (s, v, l, c, e) => {
        const m = /^\{v([0-9]+)\.(\w+)(?:-v([0-9]+)\.\2)?\}$/.exec(s) || no(s), t = Number(m[1]), a = readArr(m[2]), n = m[3] ? (Number(m[3]) - t + 32) % 32 + 1 : 1;
        const o = Object.keys(COUNT).find((k) => COUNT[k] === n);
        return { t, q: a.q, z: a.size, ...('o' in e.pos ? { o: Number(o) } : {}) };
      }],
    post: [num, (v) => String(post(v)), (s, v) => (int(s) === post(v) ? {} : no(s))],
    to: [num, (v, l, c, e) => {
      const off = e.kinds[l] === 'ADR' ? sext(v.i * 4 + v.l, 21) : sext(v.i, TARGET[e.kinds[l]]) * 4;
      return c.labelAt.get(c.at + off) || '.' + (off < 0 ? off : '+' + off);
    }, (s, v, l, c, e) => {
      const off = c.labels.has(s) ? c.labels.get(s) * 4 - c.at : /^\.[-+][0-9]+$/.test(s) ? int(s.slice(1).replace('+', '')) : no(s), n = TARGET[e.kinds[l]];
      return n === 21 ? { i: Math.floor(mod(off, 21) / 4), l: mod(off, 21) % 4 } : { i: mod(off / 4, n) };
    }],
    C: [word, (v, l) => COND[v[l]], (s, v, l) => ({ [l]: pick(COND, s) })],
    ARR: [word, (v) => arr(v.q, v.z), (s) => { const a = readArr(s); return { q: a.q, z: a.size }; }],
    FARR: [word, (v) => arr(v.q, v.s + 2), (s) => { const a = readArr(s); return a.size > 1 ? { q: a.q, s: a.size - 2 } : no(s); }],
  };
  const filter = (e, l, name) => {
    const k = e.kinds[l] || '';
    if (name || FILTERS[k]) return FILTERS[name || k];
    if (k === 'S') return [num, (v) => String(sext(v[l], e.pos[l].length)), (s) => ({ [l]: mod(int(s), e.pos[l].length) })];
    if (k[0] === 'R') {                 // the field F says x or w, and the first register read decides it
      const of = (x) => (x ? 'X' : 'W') + k.slice(1);
      return [word, (v) => reg(of(v.F), v[l]), (s, v) => { const F = 'F' in v ? v.F : s[0] === 'w' ? 0 : 2 ** e.pos.F.length - 1; return { F, [l]: readReg(of(F), s) }; }];
    }
    return /^([XWVD]|SR$)/.test(k) ? [word, (v) => reg(k, v[l]), (s) => ({ [l]: readReg(k, s) })] : FILTERS.dec;
  };

  // ---------------------------------------------------------------------------------------------- the table
  /** `l=N l!=@m l<@m+N` -> [{l, op, ref, n}]: all must hold. */
  const conds = (text) => text.split(' ').filter(Boolean).map((t) => {
    const m = /^(\w)(=|!=|<|>)(?:(\d+)|@(\w)(?:\+(\d+))?)$/.exec(t);
    if (!m) throw new Error('bad condition ' + t);
    return { l: m[1], op: m[2], ref: m[4], n: Number(m[3] || m[5] || 0) };
  });
  const holds = (cs, v) => cs.every(({ l, op, ref, n }) => { const a = v[l], b = (ref ? v[ref] : 0) + n; return op === '=' ? a === b : op === '!=' ? a !== b : op === '<' ? a < b : a > b; });
  const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

  /** Table JSON -> entries with their masks, field bits and spellings, and the spellings by first name. */
  function compile(T) {
    if (T.wasm) return compileWasm(T);
    const ops = [], byOp = new Map();
    for (const o of T.ops) {
      const bits = o.pat.replace(/ /g, ''), pos = {};
      let mask = 0, val = 0;
      [...bits].forEach((ch, k) => {
        const b = 31 - k;
        if (ch === '0' || ch === '1') { mask = (mask | 1 << b) >>> 0; if (ch === '1') val = (val | 1 << b) >>> 0; } else (pos[ch] = pos[ch] || []).push(b);
      });
      const e = { name: o.name, cls: o.class, arm: o.arm, mask, val, pos, kinds: Object.fromEntries(o.f.split(' ').map((s) => s.split(':'))), undef: (o.undef || []).map(conds) };
      e.where = (o.where || '').split(' ').filter(Boolean).map((s) => { const [l, vs] = s.split('='); return { l, vs: vs.split(',').map(Number) }; });
      e.forms = o.asm.map((text) => {
        const i = text.indexOf('=> '), template = text.slice(i + 3), parts = template.split(/\{(\w)(?::(\w+))?\}/), lits = [], holes = [];
        for (let j = 0; j < parts.length; j += 3) { lits.push(parts[j]); if (j + 1 < parts.length) holes.push({ l: parts[j + 1], f: filter(e, parts[j + 1], parts[j + 2]) }); }
        return { e, conds: conds(text.slice(0, i)), lits, holes, rx: new RegExp('^' + lits.map((x, j) => esc(x) + (holes[j] ? holes[j].f[0] : '')).join('') + '$') };
      });
      for (const f of e.forms) { const k = /^\w+/.exec(f.lits[0])[0]; byOp.set(k, [...(byOp.get(k) || []), f]); }
      ops.push(e);
    }
    return { ops, byOp, classes: [...new Set(ops.map((o) => o.cls))] };
  }
  const unpack = (e, w) => Object.fromEntries(Object.entries(e.pos).map(([l, bits]) => [l, bits.reduce((v, b) => v * 2 + (w >>> b & 1), 0)]));
  const decode = (T, w) => T.ops.find((e) => ((w & e.mask) >>> 0) === e.val && e.where.every(({ l, vs }) => vs.includes(unpack(e, w)[l])));

  /** The canonical line of a code word, or null when the table has no spelling for it. c: {at, labels, labelAt}. */
  function spell(T, w, c) {
    const e = decode(T, w), v = e && unpack(e, w);
    if (!e || e.undef.some((u) => holds(u, v))) return null;
    for (const f of e.forms) {
      if (!holds(f.conds, v)) continue;
      const t = f.holes.map(({ l, f: flt }) => flt[1](v, l, c, e));
      if (!t.includes(null)) return f.lits.map((x, j) => x + (j < t.length ? t[j] : '')).join('');
    }
    return null;
  }

  /** A canonical instruction line -> its word. */
  function read(T, s, c) {
    const op = /^\w*/.exec(s)[0];
    const text = s.replace(/#/g, '');
    let why = T.byOp.has(op) ? 'not a spelling of ' + op : 'no instruction ' + op + ' in the table';
    for (const f of T.byOp.get(op) || []) {
      f.plain = f.plain || new RegExp(f.rx.source.replace(/#/g, ''));
      const m = f.plain.exec(text);
      if (!m) continue;
      try {
        const v = {}, e = f.e;
        f.holes.forEach(({ l, f: flt }, j) => { for (const [a, x] of Object.entries(flt[2](m[j + 1], v, l, c, e))) { if (a in v && v[a] !== x) no(m[j + 1]); v[a] = x; } });
        for (const k of f.conds) if (k.op === '=' && !(k.l in v) && (!k.ref || k.ref in v)) v[k.l] = (k.ref ? v[k.ref] : 0) + k.n;
        if (!holds(f.conds, v)) continue;
        let w = e.val;
        for (const [l, bits] of Object.entries(e.pos)) {
          if (!Number.isInteger(v[l]) || v[l] < 0 || v[l] >= 2 ** bits.length) no(s);
          bits.forEach((b, j) => { w = (w | (Math.floor(v[l] / 2 ** (bits.length - 1 - j)) & 1) << b) >>> 0; });
        }
        if (spell(T, w, c) === s) return w;
        why = 'not canonical: ' + (spell(T, w, c) || 'no spelling');
      } catch (err) { why = err.message; }
    }
    throw new Error(why + ' (`ilk fmt` explains)');
  }

  // ---------------------------------------------------------------------------------------------- listing model
  const f32 = new Float32Array(1), u32 = new Uint32Array(f32.buffer);
  const LABEL = /^L[1-9][0-9]*:$/;

  /** items: [{t:'text', s}], [{t:'el', tag, attrs, text}] and [{t:'gen', text}] in document order. Returns {rows, words}. */
  function analyze(items, T) {
    const rows = [], labels = new Map(), labelAt = new Map();
    let n = 0;
    for (const it of items) {
      if (it.t === 'el') { rows.push({ k: 'el', tag: it.tag, attrs: it.attrs, text: it.text, at: n }); continue; }
      if (it.t === 'gen') { rows.push({ k: 'gen', text: it.text }); continue; }
      for (const s of it.s.split('\n')) {
        if (!s) continue;
        if (LABEL.test(s)) { const name = s.slice(0, -1); rows.push({ k: 'label', name, at: n }); labels.set(name, n); labelAt.set(4 * n, name); }
        else rows.push({ k: 'w', s, idx: n++ });
      }
    }
    const words = [];
    for (const r of rows) {
      if (r.k !== 'w') continue;
      const s = r.s;
      try {
        let m;
        if ((m = /^\.float (-?[0-9]+(?:\.[0-9]+)?)$/.exec(s))) { f32[0] = Number(m[1]); r.word = u32[0]; r.cls = 'data'; r.what = '32-bit float'; }
        else if ((m = /^\.(word|inst) 0x([0-9a-f]{8})$/.exec(s))) {
          r.word = parseInt(m[2], 16) >>> 0;
          r.cls = m[1] === 'word' ? 'data' : 'raw';
          r.what = m[1] === 'word' ? 'data, ' + r.word : 'an instruction the table has no spelling for';
        } else {
          r.word = read(T, s, { at: r.idx * 4, labels, labelAt });
          const e = r.e = decode(T, r.word), v = unpack(e, r.word);
          r.cls = e.cls;
          const ids = e.arm.split(' ');        // an entry of several ids has one per register count; the fields say which
          r.what = ids[0] + (ids.length > 1 ? ' …' : '') + '\n' + Object.entries(v).map(([l, x]) => l + '=' + x).join(' ');
        }
      } catch (err) { r.err = err.message; r.cls = 'err'; r.word = null; }
      words.push(r.word);
    }
    return { rows, words, labels, labelAt };
  }

  // ---------------------------------------------------------------------------------------------- WebAssembly
  // A .ilk.wasm.htm listing is a module in the text format (ilk/mc/wasm.py has the convention). The viewer colours each
  // instruction by its class in wasm.toml, links `$L<n>` branches to their block, and on hover shows the instruction's
  // bytes: the opcode and its immediates, encoded here from the table's IMM kinds, or the line's own `(@bytes …)`.
  // Field lines (`(func`, `(memory 1)`, ...) own bytes in places of the module the viewer does not lay out: `ilk words`
  // prints those.
  function compileWasm(T) {
    const byName = new Map();
    for (const [code, name, imm, cls] of T.ops) {
      const c = parseInt(code, 16), o = { code: c, name, imm, cls };
      if (byName.has(name)) byName.get(name).push(o); else byName.set(name, [o]);
    }
    return { wasm: true, byName, imm: T.imm, classes: ['ctl', 'var', 'mem', 'const', 'cmp', 'alu', 'conv', 'ref', 'simd', 'vfp', 'field'] };
  }
  const VALB = { i32: 0x7f, i64: 0x7e, f32: 0x7d, f64: 0x7c, v128: 0x7b, funcref: 0x70, externref: 0x6f };
  const NATURAL = { m0: 0, m1: 1, m2: 2, m3: 3, m4: 4 };
  function uleb(v) { v = BigInt(v); const out = []; do { let b = Number(v & 127n); v >>= 7n; if (v) b |= 128; out.push(b); } while (v); return out; }
  function sleb(v) {
    v = BigInt(v); const out = [];
    for (;;) { const b = Number(v & 127n); v >>= 7n; const done = (v === 0n && !(b & 64)) || (v === -1n && (b & 64)); out.push(done ? b : b | 128); if (done) return out; }
  }
  function fbits(t, w) {                 // a float's text -> its bytes, little-endian
    const dv = new DataView(new ArrayBuffer(w / 8)), neg = t[0] === '-', b = t.replace(/^[-+]/, ''), nb = w === 32 ? 23 : 52;
    const m = /^nan(?::0x([0-9a-f]+))?$/.exec(b);
    if (m) {
      const p = m[1] ? BigInt('0x' + m[1]) : 1n << BigInt(nb - 1), e = w === 32 ? 0xffn : 0x7ffn;
      const x = (neg ? 1n : 0n) << BigInt(w - 1) | e << BigInt(nb) | p;
      if (w === 32) dv.setUint32(0, Number(x), true); else dv.setBigUint64(0, x, true);
    } else {
      const x = b === 'inf' ? (neg ? -Infinity : Infinity) : Number(t);
      if (Number.isNaN(x)) throw new Error('not a float: ' + t);
      if (w === 32) dv.setFloat32(0, x, true); else dv.setFloat64(0, x, true);
    }
    return [...new Uint8Array(dv.buffer)];
  }
  function unhex(s) {                    // "\10\85\80" -> [16, 133, 128]
    const out = []; for (const m of s.matchAll(/\\([0-9a-f]{2})/g)) out.push(parseInt(m[1], 16)); return out;
  }

  /** One instruction line (indentation and `(@bytes …)` removed) -> {op, bytes}. stack: the open blocks' labels. */
  function wasmIns(T, s, stack) {
    const name = s.split(' ')[0], rest = s.slice(name.length).trim();
    const ops = T.byName.get(name);
    if (!ops) throw new Error('`' + name + '` is not in wasm.toml');
    const op = ops.find((o) => o.imm === 'sel') && /\(result/.test(rest) ? ops.find((o) => o.imm === 'sel') : ops[0];
    const code = op.code < 256 ? [op.code] : [op.code >> 8, ...uleb(op.code & 255)];
    const tok = rest ? rest.split(' ') : [], k = op.imm;
    const depth = (t) => { if (t[0] !== '$') return Number(t); const d = stack.length - 1 - stack.lastIndexOf(t); if (d >= stack.length) throw new Error('no block ' + t); return d; };
    const typeOf = () => { const m = /\(type (\d+)\)/.exec(rest); return m ? Number(m[1]) : null; };
    let imm = [];
    if (k === 'bt') {
      const t = typeOf(), m = /\(result (\w+)\)/.exec(rest);
      imm = t !== null ? sleb(t) : m ? [VALB[m[1]]] : [0x40];
    } else if (k === 'l') imm = uleb(depth(tok[0]));
    else if (k === 'lt') { const ds = tok.map(depth); imm = [...uleb(ds.length - 1), ...ds.flatMap((d) => uleb(d))]; }
    else if (['f', 'loc', 'glo', 'tab', 'd', 'e'].includes(k)) imm = uleb(tok[0]);
    else if (k === 'dm') imm = [...uleb(tok[0]), 0];
    else if (k === 'ci') imm = [...uleb(typeOf()), ...uleb(/^\d/.test(tok[0] || '') ? tok[0] : 0)];
    else if (k === 'sel') { const ts = (/\(result([^)]*)\)/.exec(rest)[1] || '').trim().split(/\s+/).filter(Boolean); imm = [...uleb(ts.length), ...ts.map((t) => VALB[t])]; }
    else if (k in NATURAL) {
      const o = /offset=(\d+)/.exec(rest), a = /align=(\d+)/.exec(rest);
      imm = [...uleb(a ? Math.log2(Number(a[1])) : NATURAL[k]), ...uleb(o ? o[1] : 0)];
    } else if (k === 'mem') imm = [0];
    else if (k === 'mm') imm = [0, 0];
    else if (k === 'i32' || k === 'i64') imm = sleb(tok[0]);
    else if (k === 'f32') imm = fbits(tok[0], 32);
    else if (k === 'f64') imm = fbits(tok[0], 64);
    else if (k === 'v16') imm = tok[0] === 'f32x4' ? tok.slice(1, 5).flatMap((w) => fbits(w, 32)) :
      tok.slice(1, 5).flatMap((w) => { const v = Number(w); return [v & 255, (v >>> 8) & 255, (v >>> 16) & 255, v >>> 24]; });
    else if (k === 'ln') imm = [Number(tok[0])];
    else if (k === 'ht') imm = [tok[0] === 'func' ? 0x70 : 0x6f];
    else if (k === 'et') imm = tok.length > 1 ? [...uleb(tok[1]), ...uleb(tok[0])] : [...uleb(tok[0]), 0];   // table 0 is not printed
    else if (k === 'tt') imm = tok.length ? [...uleb(tok[0]), ...uleb(tok[1])] : [0, 0];
    return { op, bytes: [...code, ...imm] };
  }

  /** analyze() for a WebAssembly listing: rows with their class, bytes and hover text, and the labels by function. */
  function analyzeWasm(items, T) {
    const rows = [], labels = new Map();
    let n = 0, fn = -1, stack = [];
    for (const it of items) {
      if (it.t === 'el') { rows.push({ k: 'el', tag: it.tag, attrs: it.attrs, text: it.text, at: n }); continue; }
      if (it.t !== 'text') continue;
      for (const line of it.s.split('\n')) {
        if (!line.trim()) continue;
        const s = line.trim(), r = { k: 'w', wasm: true, s: line, idx: n++, fn };
        rows.push(r);
        try {
          if (s.startsWith('(func')) { fn += 1; r.fn = fn; stack = []; }
          if (s[0] === '(' || s[0] === '"' || s === ')') {
            r.cls = s.startsWith('(@raw') ? 'raw' : 'field';
            const b = /\(@(?:bytes|raw) ("[^"]*")\)/.exec(s);
            if (b) r.bytes = unhex(b[1]);
            r.what = s.startsWith('(@raw') ? 'bytes the table cannot read, to the end of the function' :
              b ? 'this line\'s own bytes (not the canonical encoding)' : s === ')' ? '' : 'a field: `ilk words` prints its bytes';
            if (s === ')' && line.startsWith('  )')) stack = [];
            continue;
          }
          const own = /\s*\(@bytes ("[^"]*")\)$/.exec(s), text = own ? s.slice(0, own.index) : s;
          const name = text.split(' ')[0];
          if (name === 'end') stack.pop();
          const { op, bytes } = wasmIns(T, text, stack);
          r.cls = op.cls; r.op = op.name; r.bytes = own ? unhex(own[1]) : bytes; r.canonical = bytes; r.e = true;
          r.what = op.name + (op.imm === '-' ? '' : '  (' + op.imm + ': ' + (T.imm[op.imm] || '').replace(/^as m0,/, 'a memory argument,').split(/[:;] /)[0] + ')') +
            (own ? '\nnot canonical: the canonical bytes are ' + bytes.map((x) => x.toString(16).padStart(2, '0')).join(' ') : '');
          if (['block', 'loop', 'if'].includes(name)) {
            const lab = /^\w+ (\$L\d+)/.exec(text);
            stack.push(lab ? lab[1] : null);
            if (lab) { r.def = fn + ':' + lab[1]; labels.set(r.def, r.idx); }
          }
          r.refs = (text.match(/\$L\d+/g) || []).filter((l) => !(['block', 'loop', 'if'].includes(name) && text.startsWith(name + ' ' + l)));
        } catch (err) { r.err = err.message; r.cls = 'err'; }
      }
    }
    return { rows, labels, words: rows.filter((r) => r.bytes).map((r) => r.bytes) };
  }

  /** The module a WebAssembly listing describes: analyzeWasm's rows -> its bytes, as wasm.py's encode() makes them. Leaves in each
   *  instruction's row the byte where it starts (`at`), so that an engine's complaint can find its line. */
  function assembleWasm(rows, T) {
    const SECS = ['custom', 'type', 'import', 'func', 'table', 'memory', 'global', 'export', 'start', 'elem', 'code', 'data'], KINDS = ['func', 'table', 'memory', 'global'];
    const sized = (b) => [...uleb(b.length), ...b], vec = (xs) => [...uleb(xs.length), ...xs.flat()];
    const text = (s) => { const b = []; for (let i = 0; i < s.length; i++) if (s[i] === '\\') { b.push(parseInt(s.slice(i + 1, i + 3), 16)); i += 2; } else b.push(s.charCodeAt(i)); return b; };
    const strings = (s) => [...s.matchAll(/"([^"]*)"/g)].map((m) => text(m[1]));
    const list = (s, w) => { const m = new RegExp('\\(' + w + '([^()]*)\\)').exec(s); return m ? m[1].trim().split(/\s+/).filter(Boolean) : []; };
    const lim = (a) => (a.length > 1 ? [1, ...uleb(a[0]), ...uleb(a[1])] : [0, ...uleb(a[0])]);
    const expr = (s) => [...s.trim().split(/ (?=[a-z]\w*\.[a-z])/).flatMap((x) => {
      const own = /^(.*?)\s*\(@bytes ("[^"]*")\)$/.exec(x); return own ? unhex(own[2]) : wasmIns(T, x, []).bytes; }), 0x0b];
    const secs = SECS.map(() => []), funcs = [], customs = [];
    let f = null, open = null, needCount = false, count = null;
    const ownOf = (s) => {                     // `(@bytes "…")` right inside a field is the field's own bytes; deeper, an instruction's
      let d = 0;
      for (const m of s.matchAll(/\(@bytes ("[^"]*")\)|"[^"]*"|[()]/g)) {
        if (m[1]) { if (d === 1 && !s.startsWith('(global')) return unhex(m[1]); } else if (m[0] === '(') d++; else if (m[0] === ')') d--;
      }
      return null;
    };
    const field = (s) => {                     // one field's whole text -> its entry
      const own = ownOf(s);
      const kind = /^\(@?(\w+)/.exec(s)[1], id = SECS.indexOf(kind);
      if (kind === 'datacount') { count = true; return; }
      if (kind === 'custom') {
        const [name, ...data] = strings(s), place = /^\(@custom "[^"]*" \((before first|before code|after (\w+))\)/.exec(s);
        customs.push({ after: place[1] === 'before first' ? 0 : place[1] === 'before code' ? 12 : SECS.indexOf(place[2]), b: [...sized(name), ...data.flat()] });
        return;
      }
      let b = own;
      if (!b && kind === 'type') b = [0x60, ...vec(list(s, 'param').map((t) => [VALB[t]])), ...vec(list(s, 'result').map((t) => [VALB[t]]))];
      else if (!b && kind === 'import') {
        const [mod, name] = strings(s), d = /"[^"]*" "[^"]*" \((\w+) (.*)\)\)$/.exec(s), a = d[2].split(' ');
        b = [...sized(mod), ...sized(name), KINDS.indexOf(d[1]), ...(d[1] === 'func' ? uleb(/type (\d+)/.exec(d[2])[1]) : d[1] === 'table' ? [VALB[a.pop()], ...lim(a)] :
          d[1] === 'memory' ? lim(a) : [VALB[a[a.length - 1].replace(')', '')], a[0] === '(mut' ? 1 : 0])];
      } else if (!b && kind === 'table') { const a = s.slice(7, -1).split(' '), t = a.pop(); b = [VALB[t], ...lim(a)]; }
      else if (!b && kind === 'memory') b = lim(s.slice(8, -1).split(' '));
      else if (!b && kind === 'global') { const m = /^\(global (?:\(mut (\w+)\)|(\w+)) (.*)\)$/.exec(s); b = [VALB[m[1] || m[2]], m[1] ? 1 : 0, ...expr(m[3])]; }
      else if (!b && kind === 'export') { const m = /\((\w+) (\d+)\)\)$/.exec(s); b = [...sized(strings(s)[0]), KINDS.indexOf(m[1]), ...uleb(m[2])]; }
      else if (!b && kind === 'start') b = uleb(s.slice(7, -1));
      else if (!b && (kind === 'elem' || kind === 'data')) {
        const at = /^\((?:elem|data) (?:\(table (\d+)\) )?\((?:offset )?([a-z]\w*\.[^()]*(?:\(@bytes[^()]*\)[^()]*)*)\) ?/.exec(s);
        if (kind === 'data') b = at ? [0, ...expr(at[2]), ...sized(strings(s.slice(at[0].length)).flat())] : [1, ...sized(strings(s).flat())];
        else {
          const fs = vec(/func([ \d]*)\)$/.exec(s)[1].split(' ').filter(Boolean).map(uleb));
          b = at ? (at[1] ? [2, ...uleb(at[1]), ...expr(at[2]), 0, ...fs] : [0, ...expr(at[2]), ...fs]) : [s.startsWith('(elem declare') ? 3 : 1, 0, ...fs];
        }
      }
      secs[id].push(b);
    };
    const depth = (s) => { const t = s.replace(/"[^"]*"/g, ''); return (t.match(/\(/g) || []).length - (t.match(/\)/g) || []).length; };
    for (const r of rows) {
      if (r.k !== 'w') continue;
      if (r.err) throw new Error(r.s.trim() + ': ' + r.err);
      const s = r.s.trim();
      if (open) { open += ' ' + s; if (depth(open) === 0) { field(open); open = null; } continue; }      // a long string, one piece per line
      if (s === '(module') continue;
      if (s.startsWith('(func')) { f = { type: r.bytes || uleb(/\(type (\d+)/.exec(s)[1]), loc: null, code: [], tail: [0x0b], rows: [] }; funcs.push(f); if (depth(s) === 0) f = null; continue; }
      if (f) {
        if (s === ')') f = null;
        else if (s.startsWith('(local')) {
          const runs = [];
          for (const t of s.slice(6, s.indexOf(')')).trim().split(' ').filter(Boolean)) if (runs.length && runs[runs.length - 1][1] === t) runs[runs.length - 1][0]++; else runs.push([1, t]);
          f.loc = r.bytes || vec(runs.map(([n, t]) => [...uleb(n), VALB[t]]));
        } else if (s.startsWith('(@raw')) f.tail = r.bytes;
        else { f.rows.push([r, f.code.length]); f.code.push(...r.bytes); if (r.op === 'memory.init' || r.op === 'data.drop') needCount = true; }
        continue;
      }
      if (s === ')') continue;
      if (depth(s) > 0) open = s; else field(s);
    }
    const out = [0, 0x61, 0x73, 0x6d, 1, 0, 0, 0];
    const put = (id, body) => out.push(id, ...sized(body)), after = (id) => { for (const c of customs) if (c.after === id) put(0, c.b); };
    after(0);
    for (const id of [1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 10, 11]) {
      if (id === 12) { if (needCount || count) put(12, uleb(secs[11].length)); }
      else if (id === 3) { if (funcs.length) put(3, vec(funcs.map((x) => x.type))); }
      else if (id === 8) { if (secs[8].length) put(8, secs[8][0]); }
      else if (id === 10 && funcs.length) {
        const bodies = funcs.map((x) => sized([...(x.loc || [0]), ...x.code, ...x.tail])), body = vec(bodies);
        let at = out.length + 1 + uleb(body.length).length + uleb(funcs.length).length;
        funcs.forEach((x, i) => { at += bodies[i].length; for (const [r, k] of x.rows) r.at = at - x.tail.length - x.code.length + k; });
        put(10, body);
      } else if (id === 10) continue;
      else if (secs[id].length) put(id, vec(secs[id]));
      after(id);
    }
    return Uint8Array.from(out);
  }

  // ---------------------------------------------------------------------------------------------- plain words
  // say.toml holds the words and its header the format: `PATTERN => WORDS`, first match wins.
  const COUNTS = { 2: 'two', 4: 'four', 8: 'eight', 16: 'sixteen' };
  const WHEN = { eq: 'they are equal', ne: 'they differ', lt: 'the first is smaller', le: 'the first is not larger', gt: 'the first is larger', ge: 'the first is not smaller',
    mi: 'the result was below 0', pl: 'the result was 0 or more', vs: 'it did not fit', vc: 'it fitted', al: 'always', nv: 'always' };
  Object.assign(WHEN, { lo: WHEN.lt, cc: WHEN.lt, ls: WHEN.le, hi: WHEN.gt, hs: WHEN.ge, cs: WHEN.ge });
  const SAYF = {
    pow2: (s) => String(2n ** BigInt(s)),
    bytes: (s) => String({ x: 8, d: 8, w: 4, s: 4 }[s[0]]),
    cond: (s) => WHEN[s],
    lanes: (s) => COUNTS[parseInt(s, 10)] + ' at once',
    list: (s) => { const [a, b] = s.slice(1, -1).replace(/\.\w+/g, '').split('-'); return !b ? a : a + (b.slice(1) - a.slice(1) === 1 ? ' and ' : ' to ') + b; },
    box: (s, names) => (names && names[s]) || 'box ' + s,
    pages: (s) => (s >= 16 ? Number(s) / 16 + ' MB' : s * 64 + ' KB'),
  };
  function compileSay(rows) {
    return rows.map((row) => {
      const i = row.indexOf(' => '), seen = new Set();
      const rx = row.slice(0, i).split(/(\{\w(?:=[^}]*)?\}|…$)/).map((p) => {
        const m = /^\{(\w)(?:=([^}]*))?\}$/.exec(p);
        if (!m) return p === '…' ? '(?<rest>[^]*)' : esc(p);
        if (seen.has(m[1])) return '\\k<' + m[1] + '>';
        seen.add(m[1]);
        return '(?<' + m[1] + '>' + (m[2] ? m[2].split('|').map(esc).join('|') : '\\{[^{}]*\\}|[^\\s,()\\[\\]{}#!]+') + ')';
      }).join('');
      return { rx: new RegExp('^' + rx + '$'), words: row.slice(i + 4) };
    });
  }
  const said = {};
  /** The first row of say.toml, from row `i` on, that fits a line: [its number, the match], or null. */
  function sayRow(isa, line, i = 0) {
    const s = line.trim().replace(/\s*\(@bytes "[^"]*"\)/, ''), rows = said[isa] || (said[isa] = compileSay(SAY[isa] || []));
    for (; i < rows.length; i++) { const m = rows[i].rx.exec(s); if (m) return [i, m]; }
    return null;
  }
  /** What a listing line does, in plain words, or null. names: {local index: name} for WebAssembly locals. */
  function say(isa, line, names) {
    const r = sayRow(isa, line);
    return r && said[isa][r[0]].words.replace(/\{(\w)(?::(\w+))?\}/g, (_, l, f) => (f ? SAYF[f](r[1].groups[l], names) : r[1].groups[l]));
  }

  // ---------------------------------------------------------------------------------------------- the story's key
  function sha256(data) {
    const K = [], H = [], n = data.length, len = (n + 72) & ~63, b = new Uint8Array(len), dv = new DataView(b.buffer), w = new Int32Array(64);
    const part = (x) => ((x - Math.floor(x)) * 2 ** 32) | 0, rot = (x, k) => (x >>> k) | (x << (32 - k));
    for (let p = 2; K.length < 64; p++) { let d = 2; while (p % d) d++; if (d === p) { if (H.length < 8) H.push(part(Math.sqrt(p))); K.push(part(Math.cbrt(p))); } }
    b.set(data); b[n] = 0x80; dv.setUint32(len - 4, n * 8); dv.setUint32(len - 8, Math.floor(n / 2 ** 29));
    for (let at = 0; at < len; at += 64) {
      let [a, c, d, e, f, g, h, k] = H;
      for (let i = 0; i < 64; i++) {
        if (i < 16) w[i] = dv.getInt32(at + 4 * i);
        else { const x = w[i - 15], y = w[i - 2]; w[i] = w[i - 16] + w[i - 7] + (rot(x, 7) ^ rot(x, 18) ^ (x >>> 3)) + (rot(y, 17) ^ rot(y, 19) ^ (y >>> 10)); }
        const t = (k + (rot(f, 6) ^ rot(f, 11) ^ rot(f, 25)) + ((f & g) ^ (~f & h)) + K[i] + w[i]) | 0;
        const u = ((rot(a, 2) ^ rot(a, 13) ^ rot(a, 22)) + ((a & c) ^ (a & d) ^ (c & d))) | 0;
        k = h; h = g; g = f; f = (e + t) | 0; e = d; d = c; c = a; a = (t + u) | 0;
      }
      [a, c, d, e, f, g, h, k].forEach((x, i) => { H[i] = (H[i] + x) | 0; });
    }
    return H.map((x) => hex8(x >>> 0)).join('');
  }
  /** What a story is about: gloss.py's key() of the lines on the page, or null when one can't be read. */
  function glossKey(rows, T) {
    const w = rows.filter((r) => r.k === 'w');
    if (w.some((r) => r.err)) return null;
    const body = T.wasm ? assembleWasm(rows, T) : [...w.flatMap(({ word: x }) => [x & 255, (x >>> 8) & 255, (x >>> 16) & 255, x >>> 24]), ...w.map((r) => (r.cls === 'data' ? 100 : 120))];
    return sha256(Uint8Array.from([...new TextEncoder().encode('ilk-gloss\0' + (T.wasm ? 'wasm' : 'a64') + '\0'), ...body])).slice(0, 16);
  }

  // ---------------------------------------------------------------------------------------------- DOM
  const CSS = `
ilk-mc[enhanced]{--bg:#fbfaf7;--fg:#222;--mut:#777;--hl:#ffe58a;--bd:#d8d4c8;
 --alu:#1d4ed8;--logic:#7e22ce;--move:#0369a1;--branch:#c2410c;--mem:#15803d;--vint:#a16207;--vmove:#4d7c0f;--vfp:#be185d;--vmem:#0f766e;--data:#6b7280;--raw:#b91c1c;--err:#b91c1c;
 display:block;background:var(--bg);color:var(--fg);border:1px solid var(--bd);border-radius:6px;padding:.6em .8em;margin:.5em;line-height:1.45;font-size:14px;position:relative}
@media (prefers-color-scheme:dark){ilk-mc[enhanced]{--bg:#16181c;--fg:#d6d6d6;--mut:#8a8f98;--hl:#5b4a00;--bd:#33373d;
 --alu:#7aa2ff;--logic:#c792ea;--move:#5cc8f0;--branch:#ff9966;--mem:#7fd27f;--vint:#e6c45c;--vmove:#a5d65a;--vfp:#ff7eb6;--vmem:#4fd1c5;--data:#9aa0a6;--raw:#ff6b6b;--err:#ff6b6b}}
ilk-mc[enhanced]{--ctl:var(--branch);--var:var(--move);--const:var(--vint);--cmp:var(--logic);--conv:var(--vfp);--ref:var(--vmem);--simd:var(--vfp);--field:var(--data)}
ilk-mc[enhanced] .bar{display:flex;flex-wrap:wrap;gap:.4em;align-items:center;margin-bottom:.5em;font:12px system-ui,sans-serif;white-space:normal}
ilk-mc[enhanced] .bar button{font:inherit;color:var(--fg);background:transparent;border:1px solid var(--bd);border-radius:4px;padding:1px 7px;cursor:pointer}
ilk-mc[enhanced] .bar button[aria-pressed=true]{background:var(--hl)}
ilk-mc[enhanced] .bar .chip{border-color:currentColor;padding:0 6px}
ilk-mc[enhanced] .bar .chip.on{background:var(--hl)}
ilk-mc[enhanced] .bar .sep{flex:1}
ilk-mc[enhanced] .bar .only{color:var(--mut)}
ilk-mc[enhanced] .row{display:block;padding:0 .3em;border-radius:3px}
ilk-mc[enhanced] .ln{color:var(--cc)}
ilk-mc[enhanced] .ln:hover{background:color-mix(in srgb,var(--cc) 14%,transparent)}
ilk-mc[enhanced] .op{font-weight:600}
ilk-mc[enhanced] .num{color:var(--fg)}
ilk-mc[enhanced] .gen{color:var(--mut);font-style:italic}
ilk-mc[enhanced] .lnk{color:var(--branch);text-decoration:underline dotted;cursor:pointer}
ilk-mc[enhanced] .lab{color:var(--branch);font-weight:700;cursor:pointer}
ilk-mc[enhanced] .lab:hover{text-decoration:underline}
ilk-mc[enhanced] .g{display:none;color:var(--mut);margin-right:1.2em;user-select:none}
ilk-mc[enhanced][data-gutter] .g{display:inline}
ilk-mc[enhanced] .say{display:none}
ilk-mc[enhanced][data-words] .ln{display:flex;flex-wrap:wrap;gap:0 2ch}
ilk-mc[enhanced][data-words] .code{flex:none;min-width:34ch}
ilk-mc[enhanced][data-words] .say{display:block;flex:1;min-width:24ch;color:var(--mut);font:13px/1.6 system-ui,sans-serif;white-space:normal;user-select:none}
@media (max-width:700px){ilk-mc[enhanced][data-words] .ln{display:block;margin-bottom:.35em}ilk-mc[enhanced][data-words] .say{padding-left:2ch}}
ilk-mc[enhanced] .story,ilk-mc[enhanced] .vc{display:none;font:14px/1.5 system-ui,sans-serif;white-space:normal}
ilk-mc[enhanced] .lines{overflow-x:auto;min-width:0}
ilk-mc[enhanced][data-story] .story{display:block;max-width:72ch;margin:.2em 0 1.2em}
.story h2{font-size:21px;line-height:1.25;margin:0 0 .5em}.story h3{font-size:14px;margin:1em 0 .2em}
.story ol{list-style:none;margin:0;padding:0}.story ul{margin:0;padding-left:1.3em}.story li{margin:.15em 0}
.story ol button{display:grid;grid-template-columns:auto 1fr;gap:0 .7em;width:100%;text-align:left;font:inherit;color:inherit;background:transparent;border:0;border-radius:5px;padding:.4em .5em;margin:0 -.5em;cursor:pointer}
.story ol button:hover,.story ol .on{background:color-mix(in srgb,currentColor 9%,transparent)}
.story ol b{display:block}
.no{display:inline-grid;place-items:center;width:1.7em;height:1.7em;border-radius:50%;box-shadow:inset 0 0 0 1px currentColor;font:600 12px/1 system-ui,sans-serif;font-variant-numeric:tabular-nums;flex:none}
.story a{color:inherit;text-decoration:underline dotted;text-underline-offset:3px}
.story table{border-collapse:collapse;margin:.4em 0;width:100%}.story th,.story td{text-align:left;vertical-align:top;padding:.25em 1em .25em 0;border-top:1px solid color-mix(in srgb,currentColor 16%,transparent)}
.story th{font-weight:400;color:var(--mut);border:0;padding-top:0}.story td:first-child{font-weight:600;min-width:8ch}
.story tbody tr:hover{background:color-mix(in srgb,currentColor 6%,transparent)}
.story summary{cursor:pointer;margin-top:1em;font-weight:600}.story p{margin:.3em 0}
.story small{display:block;color:var(--mut);font-size:12px;margin-top:1em}
@media (min-width:1080px){
 ilk-mc[enhanced][data-story]{display:grid;grid-template-columns:minmax(300px,34ch) minmax(0,1fr);gap:0 2.6em}ilk-mc[enhanced][data-story] .bar{grid-column:1/-1}
 ilk-mc[enhanced][data-story] .story{position:sticky;top:var(--top,.8em);align-self:start;max-height:calc(100vh - var(--top,.8em) - 3.6em);overflow:auto;box-sizing:border-box;padding:0 .5em}
 .story.more:after{content:'more below ↓';position:sticky;bottom:0;display:block;height:5.5em;margin:-5.5em -7px 0;padding:3.7em 7px 0;box-sizing:border-box;text-align:center;font-size:12px;line-height:1.5;color:var(--fg);background:linear-gradient(#0000,var(--bg) 60%);pointer-events:none}}      /* --top: a page with a header that stays sets it */
ilk-mc[enhanced][data-story] .vc{display:flex;gap:.7em;margin:1em 0 .2em;max-width:78ch;color:var(--fg);cursor:pointer}
ilk-mc[enhanced][data-story] .vc:first-child{margin-top:0}
.vc b{margin-right:.7ch}
ilk-mc[enhanced] .hit{background:color-mix(in srgb,var(--cc) 20%,transparent)}
ilk-mc[enhanced] .bt{display:none}
ilk-mc[enhanced][data-story] .bt{display:inline;margin-left:2ch;color:var(--err);font:12px/1 system-ui,sans-serif;user-select:none}
ilk-mc[enhanced]:focus-visible{outline:2px solid var(--branch);outline-offset:2px}
ilk-mc[enhanced] .cur{background:color-mix(in srgb,var(--cc) 18%,transparent);box-shadow:inset 3px 0 var(--cc)}
ilk-mc[enhanced] .c-err{color:var(--err);text-decoration:wavy underline}
ilk-mc[enhanced] .dim{opacity:.28}
ilk-mc[enhanced] .hl{background:var(--hl)}
ilk-mc[enhanced] .flash{animation:ilkmcflash 1.2s ease-out}
@keyframes ilkmcflash{from{background:var(--hl);outline:2px solid var(--branch)}to{background:transparent;outline:0 solid transparent}}
ilk-mc[enhanced] ilk-note{display:block;white-space:pre-wrap;color:var(--mut);font-style:italic}
ilk-mc[enhanced] ilk-note:before{content:'// '}
ilk-mc[enhanced] ilk-inv,ilk-mc[enhanced] ilk-region{display:block;color:var(--fg);background:color-mix(in srgb,var(--mem) 12%,transparent);border-left:3px solid var(--mem);padding-left:.5em;margin:1px 0;white-space:normal}
ilk-mc[enhanced] ilk-region{border-left-color:var(--vint);background:color-mix(in srgb,var(--vint) 12%,transparent)}
.ilk-tip{position:fixed;z-index:9;pointer-events:none;background:#111;color:#f2f2f2;border-radius:5px;padding:6px 10px;box-shadow:0 2px 8px #0006;max-width:min(62ch,calc(100vw - 8px));box-sizing:border-box;white-space:normal}
.ilk-tip[hidden]{display:none}
.ilk-tip b{display:block;font:600 14px/1.45 system-ui,sans-serif}
.ilk-tip p{margin:4px 0;font:13px/1.45 system-ui,sans-serif;color:#ffb4a2}
.ilk-tip small{display:block;color:#a3a8b0;font:11px/1.5 ui-monospace,monospace;white-space:pre-wrap;margin-top:2px}`;
  // The kinds of line, as the legend names them (what each line does is in say.toml). A vector is several numbers side by side.
  const CLASSNAME = { alu: 'arithmetic', logic: 'bits', move: 'copy', branch: 'jump', mem: 'memory', vint: 'vector (whole)', vmove: 'vector copy', vfp: 'vector (decimal)', vmem: 'vector memory',
    ctl: 'jump', var: 'box', const: 'number', cmp: 'compare', conv: 'convert', ref: 'table', simd: 'vector', field: 'set-up', data: 'data', raw: 'raw' };

  function ensureCss() {
    if (document.getElementById('ilk-mc-css')) return;
    if (!document.querySelector('meta[name=viewport]')) {       // listings carry none, and a phone would draw them at desktop width
      const m = document.createElement('meta'); m.name = 'viewport'; m.content = 'width=device-width, initial-scale=1'; document.head.append(m);
    }
    const s = document.createElement('style'); s.id = 'ilk-mc-css'; s.textContent = CSS; document.head.append(s);
  }
  function el(tag, cls, text) { const x = document.createElement(tag); if (cls) x.className = cls; if (text != null) x.textContent = text; return x; }

  const IlkMc = typeof HTMLElement === 'undefined' ? null : class IlkMc extends HTMLElement {
    connectedCallback() {
      if (this._done) return;
      if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', () => this.connectedCallback(), { once: true }); return; }
      const T = TABLES && TABLES[this.getAttribute('isa')];
      if (!T) return;                       // unknown ISA: leave the static listing alone
      this._done = true;
      this.T = T.c || (T.c = compile(T));
      const items = [];
      for (const n of Array.from(this.childNodes)) {
        if (n.nodeType === 3) items.push({ t: 'text', s: n.data });
        else if (n.localName === 'ilk-gen') {   // a generator's wrapper: its text is lines like any other
          items.push({ t: 'gen', text: 'generated: ' + Array.from(n.attributes).map((a) => a.name + '="' + a.value + '"').join(' ') });
          items.push({ t: 'text', s: n.textContent }, { t: 'gen', text: 'end generated' });
        } else if (n.nodeType === 1) items.push({ t: 'el', tag: n.localName, attrs: Array.from(n.attributes).map((a) => [a.name, a.value]), text: n.textContent });
      }
      this.model = this.T.wasm ? analyzeWasm(items, this.T) : analyze(items, this.T);
      this.focusCls = null; this.back = [];
      this.setAttribute('enhanced', '');
      ensureCss();
      this.build();
    }
    build() {
      const { rows } = this.model;
      this.textContent = '';
      const bar = el('div', 'bar');
      this.bGut = el('button', null, 'bytes'); this.bGut.title = 'Show where each line sits in the program, and its bytes (offset and hex)';
      this.bGut.onclick = () => { const on = this.toggleAttribute('data-gutter'); this.bGut.setAttribute('aria-pressed', on); };
      this.bGut.setAttribute('aria-pressed', 'false');
      this.bBack = el('button', null, '↩ back'); this.bBack.title = 'Return to where you jumped from'; this.bBack.disabled = true;
      this.bBack.onclick = () => { const p = this.back.pop(); if (p) this.go(p, true); this.bBack.disabled = !this.back.length; };
      this.bStory = el('button', null, 'story'); this.bStory.hidden = true;                        // shown when the story beside the listing has loaded
      this.bStory.onclick = () => { this.beat(0); this.bStory.setAttribute('aria-pressed', this.toggleAttribute('data-story')); };
      this.bSay = el('button', null, 'in words'); this.bSay.title = 'Say what every line does, beside it'; this.bSay.setAttribute('aria-pressed', 'false');
      this.bSay.onclick = () => this.bSay.setAttribute('aria-pressed', this.toggleAttribute('data-words'));
      bar.append(this.bStory, this.bSay, this.bGut, this.bBack);
      if (this.T.wasm) {
        let mod = null;
        try { mod = assembleWasm(rows, this.T); } catch (err) { /* a line this copy can't read is marked in its row */ }
        if (mod && !WebAssembly.validate(mod)) {                  // our tables take any row of instructions; an engine doesn't
          let why = '';
          try { new WebAssembly.Module(mod); } catch (err) { why = err.message; }
          const at = /@\+(\d+)$/.exec(why) || /at offset (\d+)/.exec(why), r = at && rows.find((q) => q.at === +at[1]);
          this.broken = [r ? r.idx : -1, 'No engine takes this module: ' + why.replace(/^WebAssembly\.Module\(\): |Compiling function #\d+(:"\w*")? failed: | @\+\d+$/g, '')];
          const b = el('button', null, 'does not load'); b.style.color = 'var(--err)'; b.title = this.broken[1];
          b.onclick = () => { const row = this.rowEl.get(this.broken[0]); if (row) { row.scrollIntoView({ block: 'center' }); this.pin(row); } }; bar.append(b);
        } else if (mod) {
          const b = el('button', null, 'save .wasm (' + mod.length + ' bytes)'); b.title = 'The module this listing describes, assembled here: any browser can run it';
          b.onclick = () => {
            const a = el('a'); a.download = (this.getAttribute('cell') || 'listing') + '.wasm';      // the program's name, not the page's: a listing can stand in any page
            a.href = URL.createObjectURL(new Blob([mod], { type: 'application/wasm' })); a.click();
            setTimeout(() => URL.revokeObjectURL(a.href), 1000);
          };
          bar.append(b);
        }
      }
      bar.append(el('span', 'sep'));
      const seen = new Set(rows.filter((r) => r.cls).map((r) => r.cls)); bar.append(el('span', 'only', 'show only'));
      for (const c of [...this.T.classes, 'data', 'raw']) {
        if (!seen.has(c)) continue;
        const b = el('button', 'chip', CLASSNAME[c] || c); b.style.color = 'var(--' + c + ')'; b.dataset.cls = c;
        b.title = 'Show only this kind of line'; b.onclick = () => this.spot(c); bar.append(b);
      }
      this.lines = el('div', 'lines');
      this.append(bar, this.lines);
      this.rowEl = new Map(); this.labEl = new Map(); this.refs = new Map();
      for (const r of rows) this.lines.append(this.makeRow(r));
      for (const row of this.rowEl.values()) row.onclick = () => {};      // Safari moves a tap to the nearest thing that listens to clicks itself: without this a line beside a button can't be tapped
      if (this.broken && this.rowEl.get(this.broken[0])) this.rowEl.get(this.broken[0]).querySelector('.code').classList.add('c-err');
      this.tip = el('div', 'ilk-tip'); this.tip.hidden = true; this.tip.setAttribute('role', 'status'); this.append(this.tip);
      this.tabIndex = 0; this.setAttribute('role', 'region');
      this.setAttribute('aria-label', 'Machine-code listing. The arrow keys read it line by line.');
      this.addEventListener('pointermove', (ev) => { if (ev.pointerType === 'mouse' && !this.cur) this.hover(ev); });
      this.addEventListener('pointerleave', () => { if (!this.cur) { this.tip.hidden = true; this.beat(0); } });
      this.addEventListener('click', (ev) => this.click(ev));
      this.addEventListener('keydown', (ev) => this.key(ev));
      this.addEventListener('focusout', (ev) => { if (!this.contains(ev.relatedTarget)) this.pin(null); });
      const file = location.href.replace(/[?#].*$/, '');
      if (/\.ilk\.\w+\.htm$/.test(file)) {                       // a script tag, because a page opened from disk can't read another file
        const s = document.createElement('script'); s.src = file.replace(/\.htm$/, '.gloss.js'); s.onerror = () => s.remove();
        window.ilkGloss = (g) => this.showStory(g); document.head.append(s);
      }
    }
    /** Lay a story and its comments (gloss.py) over the listing, if they are about these very lines. The story stays beside the
     *  lines; pointing at a beat lights the lines that do it, and pointing at a line lights its beat. */
    showStory(g) {
      this.bStory.hidden = false;
      if (g.key !== glossKey(this.model.rows, this.T)) {
        this.bStory.disabled = true; this.bStory.textContent = 'story: out of date'; this.bStory.title = 'The code changed after the story was written. `ilk gloss` writes it again.'; return;
      }
      const side = el('div', 'story'), beats = el('ol'), smooth = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', froms = g.comments.map((c) => c.from), last = this.rowEl.size;
      this.beatOf = new Map();                                    // line -> beat
      g.comments.forEach((c, i) => { for (let k = c.from; k < (froms[i + 1] ?? last); k++) this.beatOf.set(k, c.beat); });
      this.beats = g.story.map((b, i) => {
        const li = el('li'), x = el('button'), says = el('span', null); says.append(el('b', null, b.name), b.tells);
        x.append(el('span', 'no', i + 1), says); li.append(x); beats.append(li);
        x.onpointerenter = x.onfocus = () => this.beat(i + 1); x.onpointerleave = x.onblur = () => this.beat(0);
        x.onclick = () => { const to = this.querySelector('.vc[data-beat="' + (i + 1) + '"]'); to.scrollIntoView({ block: 'center', behavior: smooth }); };
        return x;
      });
      const list = (to, title, xs) => { if (xs.length) { const u = el('ul'); for (const x of xs) { const li = el('li'); li.append(x); u.append(li); } to.append(el('h3', null, title), u); } };
      side.append(el('h2', null, g.title), beats);
      this.bites = new Map(g.bites.map((b) => [b.at, b.what]));
      list(side, 'Where to watch out', g.bites.map((b) => {
        const row = this.rowEl.get(b.at), x = el('a', null, b.what); x.href = '#'; const mark = el('span', 'bt', '\u25c0 watch out'); mark.title = b.what; row.querySelector('.code').append(mark);
        x.onclick = (ev) => { ev.preventDefault(); row.scrollIntoView({ block: 'center', behavior: smooth }); this.pin(row); };
        return x;
      }));
      const ground = el('details'), table = el('table'), body = el('tbody'), head = el('tr');
      ground.append(el('summary', null, 'What is kept where, and what it counts on'));
      for (const t of ['Place', 'Holds', 'Moves']) head.append(el('th', null, t));
      for (const t of g.places) {
        const tr = el('tr'), lines = this.touching(t.place), lit = (on) => lines.forEach((r) => r.classList.toggle('hit', on));
        for (const k of ['place', 'holds', 'moves']) tr.append(el('td', null, t[k]));
        tr.onpointerenter = () => lit(true); tr.onpointerleave = () => lit(false); body.append(tr);
      }
      table.append(head, body); ground.append(table);
      list(ground, 'It counts on this, and does not test it', g.gaps);
      ground.append(el('h3', null, 'For an engineer'), el('p', null, g.export));
      side.append(ground); list(side, 'In doubt', g.doubts);
      side.append(el('small', null, 'Written by ' + g.by + ' on ' + g.on + ' from the lines, then read against them a second time' + (g.corrected ? ' (' + g.corrected + ' corrected)' : '') +
        '. It is a model\u2019s reading and proves nothing. The lines are the program.'));
      this.lines.before(side);
      const more = () => side.classList.toggle('more', side.scrollHeight - side.scrollTop - side.clientHeight > 4);      // many systems hide scrollbars, and a fade alone looks like a page that was cut off: while there is more below, it says so
      side.onscroll = ground.ontoggle = more; new ResizeObserver(more).observe(side);
      let was = 0;
      for (const c of g.comments) {                               // a comment goes above the notes and labels of its first line
        const vc = el('div', 'vc'), says = el('span'); vc.dataset.beat = c.beat;
        if (c.beat !== was) says.append(el('b', null, g.story[c.beat - 1].name));
        says.append(c.says); vc.append(el('span', 'no', c.beat), says); was = c.beat;
        vc.onpointerenter = () => this.beat(c.beat); vc.onpointerleave = () => this.beat(0);
        vc.onclick = () => this.beats[c.beat - 1].scrollIntoView({ block: 'nearest', behavior: smooth });
        let at = this.rowEl.get(c.from);
        while (at.previousElementSibling && !at.previousElementSibling.matches('.ln,.vc')) at = at.previousElementSibling;
        at.before(vc);
      }
      this.bStory.title = 'What this program does for someone, and which lines do it'; this.bStory.setAttribute('aria-pressed', 'true'); this.setAttribute('data-story', '');
    }
    /** Light one beat of the story and the lines that do it; 0 lets go. */
    beat(n) {
      if (!this.beats || !this.hasAttribute('data-story')) return;
      this.beats.forEach((x, i) => x.classList.toggle('on', i + 1 === n));
      for (const [i, row] of this.rowEl) row.classList.toggle('hit', this.beatOf.get(i) === n);
    }
    /** The lines that touch a place the story names: its registers (`v28 to v31`), a WebAssembly local (`box 0`) or a numbered line. */
    touching(place) {
      const bank = (c) => ('xw'.includes(c) ? 'x' : 'v'), regs = (s) => [...s.matchAll(/\b([xwvsdqbh])([12]?\d|3[01])\b/g)].map((m) => [bank(m[1]), +m[2]]), want = new Set(), at = regs(place);
      at.forEach(([b, n], i) => { const to = /\bto\b|[-–]/.test(place) && at[i + 1] && at[i + 1][0] === b ? at[i + 1][1] : n; for (let k = n; k <= to; k++) want.add(b + k); });
      const box = /^box (\d+)$/.exec(place), line = [...place.matchAll(/\bline (\d+)/g)].map((m) => +m[1]);
      return this.model.rows.filter((r) => r.k === 'w' && (line.includes(r.idx) || (r.wasm ? box && new RegExp('^\\s*local\\.\\w+ ' + box[1] + '$').test(r.s) :
        regs(r.s).some(([b, n]) => want.has(b + n))))).map((r) => this.rowEl.get(r.idx));
    }
    makeRow(r) {
      if (r.k === 'el') {
        const x = document.createElement(r.tag);
        for (const [a, v] of r.attrs) x.setAttribute(a, v);
        x.textContent = r.text; return x;
      }
      if (r.k === 'gen') return el('div', 'gen', r.text);
      if (r.wasm) return this.makeWasmRow(r);
      const row = el('div', 'row');
      if (r.k === 'label') {
        const l = el('span', 'lab', r.name + ':'); l.dataset.label = r.name; row.append(l); this.labEl.set(r.name, row); row.dataset.label = r.name; return row;
      }
      row.classList.add('ln', 'c-' + r.cls); row.style.setProperty('--cc', 'var(--' + r.cls + ')'); row.dataset.i = r.idx; row.dataset.cls = r.cls;
      this.rowEl.set(r.idx, row);
      if (r.err) { row.append(el('span', null, r.s)); row.title = r.err; return row; }
      const line = row; line.append(el('span', 'g', '+0x' + (r.idx * 4).toString(16).padStart(4, '0') + '  ' + hex8(r.word)));
      const code = el('span', 'code'); line.append(code, el('span', 'say', say('a64', r.s) || ''));
      const sp = r.s.indexOf(' ');
      code.append(el('span', 'op', sp < 0 ? r.s : r.s.slice(0, sp)));
      for (const part of sp < 0 ? [] : r.s.slice(sp).split(/(#?-?\b0x[0-9a-f]+\b|#-?[0-9.]+|\bL[0-9]+\b)/)) {
        if (!part) continue;
        const link = r.e && this.model.labels.has(part);
        const s = el('span', link ? 'lnk' : /^#|^0x/.test(part) ? 'num' : null, part);
        if (link) { s.dataset.go = part; (this.refs.get(part) || this.refs.set(part, []).get(part)).push(row); }
        code.append(s);
      }
      return row;
    }
    makeWasmRow(r) {
      const row = el('div', 'row ln c-' + r.cls);
      row.style.setProperty('--cc', 'var(--' + r.cls + ')'); row.dataset.i = r.idx; row.dataset.cls = r.cls;
      this.rowEl.set(r.idx, row);
      if (r.err) { row.append(el('span', null, r.s)); row.title = r.err; return row; }
      if (r.bytes) row.append(el('span', 'g', r.bytes.map((x) => x.toString(16).padStart(2, '0')).join(' ').padEnd(24) + ' '));
      if (r.def) { row.dataset.label = r.def; this.labEl.set(r.def, row); }
      const code = el('span', 'code'); row.append(code, el('span', 'say', say('wasm', r.s) || ''));
      for (const part of r.s.split(/(\$L\d+)/)) {
        if (!part) continue;
        if (/^\$L\d+$/.test(part)) {
          const key = r.fn + ':' + part, def = r.def === key;
          const s = el('span', def ? 'lab' : 'lnk', part);
          if (def) s.dataset.label = key; else { s.dataset.go = key; (this.refs.get(key) || this.refs.set(key, []).get(key)).push(row); }
          code.append(s);
        } else if (r.op && part.trimStart().startsWith(r.op)) {
          const lead = part.length - part.trimStart().length;
          code.append(part.slice(0, lead), el('span', 'op', r.op), part.slice(lead + r.op.length));
        } else code.append(part);
      }
      return row;
    }
    spot(c) {                                  // not `focus`: that would hide the browser's own, and the keys would never arrive
      this.focusCls = this.focusCls === c ? null : c;
      for (const row of this.rowEl.values()) row.classList.toggle('dim', !!this.focusCls && row.dataset.cls !== this.focusCls);
      for (const b of this.querySelectorAll('.chip')) b.classList.toggle('on', b.dataset.cls === this.focusCls);
    }
    go(row, quiet) {
      row.scrollIntoView({ block: 'center', behavior: 'smooth' });
      row.classList.remove('flash'); void row.offsetWidth; row.classList.add('flash');
    }
    click(ev) {
      const t = ev.target.closest('[data-go],[data-label]'), ln = ev.target.closest('.ln');
      if (!t && ln && this.contains(ln) && !String(getSelection())) { this.pin(ln === this.cur ? null : ln); return; }   // a tap reads a line; again lets go
      if (!t || !this.contains(t)) { if (this.cur && !ev.target.closest('.bar')) this.pin(null); return; }
      if (t.dataset.go) {                       // a branch: jump to the label
        const dst = this.labEl.get(t.dataset.go); if (!dst) return;
        this.back.push(t.closest('.row')); this.bBack.disabled = false; this.go(dst);
      } else {                                  // a label: light up everything that branches to it
        const rs = this.refs.get(t.dataset.label) || [], on = !rs.length || !rs[0].classList.contains('hl');
        for (const r of rs) r.classList.toggle('hl', on);
        t.closest('.row').classList.toggle('hl', on);
      }
    }
    key(ev) {
      if (ev.target !== this || ev.metaKey || ev.ctrlKey || ev.altKey) return;
      const step = { ArrowDown: 1, ArrowUp: -1 }[ev.key], rows = [...this.rowEl.values()], i = rows.indexOf(this.cur);
      if (step) { const row = rows[this.cur ? i + step : step > 0 ? 0 : rows.length - 1]; if (row) { row.scrollIntoView({ block: 'nearest' }); this.pin(row); } } else if (ev.key === 'Escape') this.pin(null);
      else if (ev.key === 'Enter' && this.cur) { const l = this.cur.querySelector('[data-go]'), to = l && this.labEl.get(l.dataset.go); if (to) { l.click(); this.pin(to.classList.contains('ln') ? to : null); } } else return;
      ev.preventDefault();
    }
    /** Keep one line's words open, by tap or key; null lets go. */
    pin(row) {
      if (this.cur) this.cur.classList.remove('cur');
      this.cur = row;
      if (!row) { this.tip.hidden = true; this.beat(0); return; }
      row.classList.add('cur');
      const b = row.getBoundingClientRect();
      this.show(row, Math.max(b.left, this.getBoundingClientRect().left) + 24, b.bottom - 14, b.top + 6);
    }
    hover(ev) {
      const row = ev.target.closest && ev.target.closest('.ln');
      if (!row || !this.contains(row)) { this.tip.hidden = true; if (!ev.target.closest('.vc,.story')) this.beat(0); return; }
      this.show(row, ev.clientX, ev.clientY, ev.clientY);
    }
    /** The tip of one line at (x, y): what it does, then how it is written in the program. `top`: where it goes when there is no room below. */
    show(row, x, y, top) {
      const r = this.model.rows.find((q) => q.k === 'w' && q.idx === +row.dataset.i), tip = this.tip, hex = (r.bytes || []).map((q) => q.toString(16).padStart(2, '0')).join(' ');
      if (this.beatOf) this.beat(this.beatOf.get(r.idx));
      const does = r.err ? null : say(r.wasm ? 'wasm' : 'a64', r.s);
      const how = r.err ? r.err : r.wasm ? [hex, r.what].filter(Boolean).join('   ') : '+0x' + (r.idx * 4).toString(16).padStart(4, '0') + '  ' + hex8(r.word) + '  ' + r.what.replace('\n', '  ');
      tip.textContent = '';
      if (does && !this.hasAttribute('data-words')) tip.append(el('b', null, does));       // with `in words` on, the line has them already
      if (this.broken && this.broken[0] === r.idx) tip.append(el('p', null, this.broken[1]));
      if (this.bites && this.bites.has(r.idx)) tip.append(el('p', null, 'Watch out: ' + this.bites.get(r.idx)));
      if (how) tip.append(el('small', null, how));
      tip.hidden = !tip.firstChild;
      const w = tip.offsetWidth, h = tip.offsetHeight;
      tip.style.left = Math.max(4, Math.min(x + 14, innerWidth - w - 8)) + 'px';
      tip.style.top = (y + 18 + h > innerHeight ? top - h - 10 : y + 18) + 'px';
    }
  };

  const api = { compile, analyze, analyzeWasm, assembleWasm, glossKey, sha256, say, sayRow, spell, read, TABLES, SAY, IlkMc };
  if (typeof customElements !== 'undefined' && typeof document !== 'undefined') {
    if (TABLES) for (const k of Object.keys(TABLES)) TABLES[k].c = compile(TABLES[k]);
    IlkMc.api = api;                                              // for a page that reads or assembles listings itself (proto/dusk.ilk/web)
    if (!customElements.get('ilk-mc')) customElements.define('ilk-mc', IlkMc);
  } else if (typeof module !== 'undefined') {
    if (TABLES) for (const k of Object.keys(TABLES)) TABLES[k].c = compile(TABLES[k]);
    module.exports = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
