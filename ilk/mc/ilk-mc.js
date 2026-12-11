/* ilk-mc.js: the viewer for machine-code listings (<col>.ilk.<isa>.htm). Design: proto/notes/ilk-mc-listing-design.md.
 *
 * One plain classic script: no build step, no dependencies, no fetch. Classic, because browsers refuse module
 * scripts on file://. A listing loads it with `<script defer src="…/ilk/mc/ilk-mc.js">`. It defines <ilk-mc>, which
 * replaces the plain text body with a coloured, clickable view. Without it the listing stays readable static HTML.
 *
 * What it adds:
 *  - colour by instruction class (the table's `class`), with a legend whose chips focus one class;
 *  - labels and branches you can click (a branch jumps to its label, a label lights up what branches to it);
 *  - hover on a line: offset, the raw word in hex, Arm's name for the encoding and its fields. The text is an alias
 *    where Arm prefers one, so this is where `mov x0, x1` shows that it is ORR;
 *  - notes and annotations inline, and an offset/hex gutter.
 *
 * The encoding table below is a generated copy of ilk/mc/a64.toml: regenerate it with `python3 ilk/mc/mkjs.py`,
 * and `python3 ilk/mc/mkjs.py --check` (run by ilk/mc/test_mc.py) fails when the two differ. File:// can't fetch
 * the TOML, which is why the copy exists. Everything else here is table interpretation: nothing per instruction.
 */
(function (root) {
  'use strict';

  /* ilk-mc:table:begin (generated from a64.toml by ilk/mc/mkjs.py; do not edit by hand) */
const TABLES = {"a64":{"ops":[{"name":"add.e","pat":"10001011001 mmmmm ooo iii nnnnn ddddd","f":"d:XS n:XS m:X o:U i:U","class":"alu","arm":"ADD_64_addsub_ext","undef":["i>4"],"asm":["d=31 o=3 i=0 => add {d}, {n}, {m}","n=31 o=3 i=0 => add {d}, {n}, {m}","d=31 o=3 => add {d}, {n}, {m}, lsl #{i}","n=31 o=3 => add {d}, {n}, {m}, lsl #{i}","i=0 => add {d}, {n}, {m}, {o:extx}","=> add {d}, {n}, {m}, {o:extx} #{i:amount}","i=0 => add {d}, {n}, {m:w}, {o:extw}","=> add {d}, {n}, {m:w}, {o:extw} #{i:amount}"]},{"name":"sub.e","pat":"11001011001 mmmmm ooo iii nnnnn ddddd","f":"d:XS n:XS m:X o:U i:U","class":"alu","arm":"SUB_64_addsub_ext","undef":["i>4"],"asm":["d=31 o=3 i=0 => sub {d}, {n}, {m}","n=31 o=3 i=0 => sub {d}, {n}, {m}","d=31 o=3 => sub {d}, {n}, {m}, lsl #{i}","n=31 o=3 => sub {d}, {n}, {m}, lsl #{i}","i=0 => sub {d}, {n}, {m}, {o:extx}","=> sub {d}, {n}, {m}, {o:extx} #{i:amount}","i=0 => sub {d}, {n}, {m:w}, {o:extw}","=> sub {d}, {n}, {m:w}, {o:extw} #{i:amount}"]},{"name":"add.r","pat":"F0001011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"alu","arm":"ADD_32_addsub_shift ADD_64_addsub_shift","undef":["h=3","F=0 i>31"],"asm":["h=0 i=0 => add {d}, {n}, {m}","=> add {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"sub.r","pat":"F1001011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"alu","arm":"SUB_32_addsub_shift SUB_64_addsub_shift","undef":["h=3","F=0 i>31"],"asm":["n=31 h=0 i=0 => neg {d}, {m}","n=31 => neg {d}, {m}, {h:shift} #{i}","h=0 i=0 => sub {d}, {n}, {m}","=> sub {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"subs.r","pat":"F1101011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"alu","arm":"SUBS_32_addsub_shift SUBS_64_addsub_shift","undef":["h=3","F=0 i>31"],"asm":["d=31 h=0 i=0 => cmp {n}, {m}","d=31 => cmp {n}, {m}, {h:shift} #{i}","n=31 h=0 i=0 => negs {d}, {m}","n=31 => negs {d}, {m}, {h:shift} #{i}","h=0 i=0 => subs {d}, {n}, {m}","=> subs {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"and.r","pat":"F0001010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"AND_32_log_shift AND_64_log_shift","undef":["F=0 i>31"],"asm":["h=0 i=0 => and {d}, {n}, {m}","=> and {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"ands.r","pat":"F1101010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"ANDS_32_log_shift ANDS_64_log_shift","undef":["F=0 i>31"],"asm":["d=31 h=0 i=0 => tst {n}, {m}","d=31 => tst {n}, {m}, {h:shift} #{i}","h=0 i=0 => ands {d}, {n}, {m}","=> ands {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"orr.r","pat":"F0101010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"ORR_32_log_shift ORR_64_log_shift","undef":["F=0 i>31"],"asm":["n=31 h=0 i=0 => mov {d}, {m}","h=0 i=0 => orr {d}, {n}, {m}","=> orr {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"orn.r","pat":"F0101010 hh 1 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"ORN_32_log_shift ORN_64_log_shift","undef":["F=0 i>31"],"asm":["n=31 h=0 i=0 => mvn {d}, {m}","n=31 => mvn {d}, {m}, {h:shift} #{i}","h=0 i=0 => orn {d}, {n}, {m}","=> orn {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"eor.r","pat":"F1001010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"EOR_32_log_shift EOR_64_log_shift","undef":["F=0 i>31"],"asm":["h=0 i=0 => eor {d}, {n}, {m}","=> eor {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"add.i","pat":"F00100010 h iiiiiiiiiiii nnnnn ddddd","f":"F:Z d:RS n:RS i:U h:U","class":"alu","arm":"ADD_32_addsub_imm ADD_64_addsub_imm","asm":["d=31 i=0 h=0 => mov {d}, {n}","n=31 i=0 h=0 => mov {d}, {n}","=> add {d}, {n}, #{i:imm12}","h=1 => add {d}, {n}, #{i}, lsl #12"]},{"name":"sub.i","pat":"F10100010 h iiiiiiiiiiii nnnnn ddddd","f":"F:Z d:RS n:RS i:U h:U","class":"alu","arm":"SUB_32_addsub_imm SUB_64_addsub_imm","asm":["=> sub {d}, {n}, #{i:imm12}","h=1 => sub {d}, {n}, #{i}, lsl #12"]},{"name":"subs.i","pat":"F11100010 h iiiiiiiiiiii nnnnn ddddd","f":"F:Z d:R n:RS i:U h:U","class":"alu","arm":"SUBS_32S_addsub_imm SUBS_64S_addsub_imm","asm":["d=31 => cmp {n}, #{i:imm12}","d=31 h=1 => cmp {n}, #{i}, lsl #12","=> subs {d}, {n}, #{i:imm12}","h=1 => subs {d}, {n}, #{i}, lsl #12"]},{"name":"and.i","pat":"100100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","arm":"AND_64_log_imm","asm":["=> and {d}, {n}, #{r:mask}"]},{"name":"and.iw","pat":"0001001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:WS n:W r:U k:U","class":"logic","arm":"AND_32_log_imm","asm":["=> and {d}, {n}, #{r:mask}"]},{"name":"ands.i","pat":"111100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:X n:X N:U r:U k:U","class":"logic","arm":"ANDS_64S_log_imm","asm":["d=31 => tst {n}, #{r:mask}","=> ands {d}, {n}, #{r:mask}"]},{"name":"ands.iw","pat":"0111001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:W n:W r:U k:U","class":"logic","arm":"ANDS_32S_log_imm","asm":["d=31 => tst {n}, #{r:mask}","=> ands {d}, {n}, #{r:mask}"]},{"name":"orr.i","pat":"101100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","arm":"ORR_64_log_imm","asm":["n=31 => mov {d}, #{r:maskmov}","=> orr {d}, {n}, #{r:mask}"]},{"name":"orr.iw","pat":"0011001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:WS n:W r:U k:U","class":"logic","arm":"ORR_32_log_imm","asm":["n=31 => mov {d}, #{r:maskmov}","=> orr {d}, {n}, #{r:mask}"]},{"name":"eor.i","pat":"110100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","arm":"EOR_64_log_imm","asm":["=> eor {d}, {n}, #{r:mask}"]},{"name":"eor.iw","pat":"0101001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:WS n:W r:U k:U","class":"logic","arm":"EOR_32_log_imm","asm":["=> eor {d}, {n}, #{r:mask}"]},{"name":"ubfm","pat":"F10100110F rrrrrr kkkkkk nnnnn ddddd","f":"F:Z d:R n:R r:U k:U","class":"logic","arm":"UBFM_32M_bitfield UBFM_64M_bitfield","where":"F=0,3","undef":["F=0 r>31","F=0 k>31"],"asm":["F=3 k=63 => lsr {d}, {n}, #{r}","F=0 k=31 => lsr {d}, {n}, #{r}","F=3 k!=63 r=@k+1 => lsl {d}, {n}, #{k:left}","F=0 k!=31 r=@k+1 => lsl {d}, {n}, #{k:left}","F=0 r=0 k=7 => uxtb {d}, {n}","F=0 r=0 k=15 => uxth {d}, {n}","k<@r => ubfiz {d}, {n}, #{r:lsb}, #{k:plus1}","=> ubfx {d}, {n}, #{r}, #{k:width}","=> ubfm {d}, {n}, #{r}, #{k}"]},{"name":"sbfm","pat":"F00100110F rrrrrr kkkkkk nnnnn ddddd","f":"F:Z d:R n:R r:U k:U","class":"logic","arm":"SBFM_32M_bitfield SBFM_64M_bitfield","where":"F=0,3","undef":["F=0 r>31","F=0 k>31"],"asm":["F=3 k=63 => asr {d}, {n}, #{r}","F=0 k=31 => asr {d}, {n}, #{r}","r=0 k=7 => sxtb {d}, {n:w}","r=0 k=15 => sxth {d}, {n:w}","F=3 r=0 k=31 => sxtw {d}, {n:w}","k<@r => sbfiz {d}, {n}, #{r:lsb}, #{k:plus1}","=> sbfx {d}, {n}, #{r}, #{k:width}","=> sbfm {d}, {n}, #{r}, #{k}"]},{"name":"lslv","pat":"F0011010110 mmmmm 001000 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"logic","arm":"LSLV_32_dp_2src LSLV_64_dp_2src","asm":["=> lsl {d}, {n}, {m}","=> lslv {d}, {n}, {m}"]},{"name":"lsrv","pat":"F0011010110 mmmmm 001001 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"logic","arm":"LSRV_32_dp_2src LSRV_64_dp_2src","asm":["=> lsr {d}, {n}, {m}","=> lsrv {d}, {n}, {m}"]},{"name":"asrv","pat":"F0011010110 mmmmm 001010 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"logic","arm":"ASRV_32_dp_2src ASRV_64_dp_2src","asm":["=> asr {d}, {n}, {m}","=> asrv {d}, {n}, {m}"]},{"name":"movz","pat":"110100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","arm":"MOVZ_64_movewide","asm":["i!=0 => mov {d}, #{i:wide}","h=0 => mov {d}, #{i}","h=0 => movz {d}, #{i}","=> movz {d}, #{i}, lsl #{h:x16}"]},{"name":"movz.w","pat":"0101001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","arm":"MOVZ_32_movewide","asm":["i!=0 => mov {d}, #{i:wide}","h=0 => mov {d}, #{i}","h=0 => movz {d}, #{i}","=> movz {d}, #{i}, lsl #{h:x16}"]},{"name":"movn","pat":"100100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","arm":"MOVN_64_movewide","asm":["i!=0 => mov {d}, #{i:notwide}","i=0 h=0 => mov {d}, #{i:notwide}","h=0 => movn {d}, #{i}","=> movn {d}, #{i}, lsl #{h:x16}"]},{"name":"movn.w","pat":"0001001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","arm":"MOVN_32_movewide","asm":["i!=0 i!=65535 => mov {d}, #{i:notwide}","i=0 h=0 => mov {d}, #{i:notwide}","h=0 => movn {d}, #{i}","=> movn {d}, #{i}, lsl #{h:x16}"]},{"name":"movk","pat":"111100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","arm":"MOVK_64_movewide","asm":["h=0 => movk {d}, #{i}","=> movk {d}, #{i}, lsl #{h:x16}"]},{"name":"movk.w","pat":"0111001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","arm":"MOVK_32_movewide","asm":["h=0 => movk {d}, #{i}","=> movk {d}, #{i}, lsl #{h:x16}"]},{"name":"madd","pat":"F0011011000 mmmmm 0 aaaaa nnnnn ddddd","f":"F:Z d:R n:R m:R a:R","class":"alu","arm":"MADD_32A_dp_3src MADD_64A_dp_3src","asm":["a=31 => mul {d}, {n}, {m}","=> madd {d}, {n}, {m}, {a}"]},{"name":"msub","pat":"F0011011000 mmmmm 1 aaaaa nnnnn ddddd","f":"F:Z d:R n:R m:R a:R","class":"alu","arm":"MSUB_32A_dp_3src MSUB_64A_dp_3src","asm":["a=31 => mneg {d}, {n}, {m}","=> msub {d}, {n}, {m}, {a}"]},{"name":"udiv","pat":"F0011010110 mmmmm 000010 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"alu","arm":"UDIV_32_dp_2src UDIV_64_dp_2src","asm":["=> udiv {d}, {n}, {m}"]},{"name":"sdiv","pat":"F0011010110 mmmmm 000011 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"alu","arm":"SDIV_32_dp_2src SDIV_64_dp_2src","asm":["=> sdiv {d}, {n}, {m}"]},{"name":"csel","pat":"F0011010100 mmmmm cccc 00 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSEL_32_condsel CSEL_64_condsel","asm":["=> csel {d}, {n}, {m}, {c}"]},{"name":"csinc","pat":"F0011010100 mmmmm cccc 01 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSINC_32_condsel CSINC_64_condsel","asm":["n=31 m=31 c<14 => cset {d}, {c:inv}","m=@n c<14 => cinc {d}, {n}, {c:inv}","=> csinc {d}, {n}, {m}, {c}"]},{"name":"csinv","pat":"F1011010100 mmmmm cccc 00 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSINV_32_condsel CSINV_64_condsel","asm":["n=31 m=31 c<14 => csetm {d}, {c:inv}","m=@n c<14 => cinv {d}, {n}, {c:inv}","=> csinv {d}, {n}, {m}, {c}"]},{"name":"csneg","pat":"F1011010100 mmmmm cccc 01 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSNEG_32_condsel CSNEG_64_condsel","asm":["m=@n c<14 => cneg {d}, {n}, {c:inv}","=> csneg {d}, {n}, {m}, {c}"]},{"name":"adr","pat":"0 ll 10000 iiiiiiiiiiiiiiiiiii ddddd","f":"d:X A:ADR","class":"move","arm":"ADR_only_pcreladdr","asm":["=> adr {d}, {A:to}"]},{"name":"b","pat":"000101 iiiiiiiiiiiiiiiiiiiiiiiiii","f":"i:B26","class":"branch","arm":"B_only_branch_imm","asm":["=> b {i:to}"]},{"name":"bl","pat":"100101 iiiiiiiiiiiiiiiiiiiiiiiiii","f":"i:B26","class":"branch","arm":"BL_only_branch_imm","asm":["=> bl {i:to}"]},{"name":"b.c","pat":"01010100 iiiiiiiiiiiiiiiiiii 0 cccc","f":"c:C i:B19","class":"branch","arm":"B_only_condbranch","asm":["=> b.{c} {i:to}"]},{"name":"cbz","pat":"F0110100 iiiiiiiiiiiiiiiiiii ttttt","f":"F:Z t:R i:B19","class":"branch","arm":"CBZ_32_compbranch CBZ_64_compbranch","asm":["=> cbz {t}, {i:to}"]},{"name":"cbnz","pat":"F0110101 iiiiiiiiiiiiiiiiiii ttttt","f":"F:Z t:R i:B19","class":"branch","arm":"CBNZ_32_compbranch CBNZ_64_compbranch","asm":["=> cbnz {t}, {i:to}"]},{"name":"tbz","pat":"b0110110 bbbbb iiiiiiiiiiiiii ttttt","f":"t:W b:U i:B14","class":"branch","arm":"TBZ_only_testbranch","asm":["=> tbz {t:bitreg}, #{b:bit}, {i:to}"]},{"name":"tbnz","pat":"b0110111 bbbbb iiiiiiiiiiiiii ttttt","f":"t:W b:U i:B14","class":"branch","arm":"TBNZ_only_testbranch","asm":["=> tbnz {t:bitreg}, #{b:bit}, {i:to}"]},{"name":"ret","pat":"1101011001011111000000 nnnnn 00000","f":"n:X","class":"branch","arm":"RET_64R_branch_reg","asm":["n=30 => ret","=> ret {n}"]},{"name":"svc","pat":"11010100000 iiiiiiiiiiiiiiii 00001","f":"i:U","class":"branch","arm":"SVC_EX_exception","asm":["=> svc #{i}"]},{"name":"ldr.i","pat":"1F11100101 iiiiiiiiiiii nnnnn ttttt","f":"F:Z t:R n:XS i:U","class":"mem","arm":"LDR_32_ldst_pos LDR_64_ldst_pos","asm":["i=0 => ldr {t}, [{n}]","=> ldr {t}, [{n}, #{i:scaled}]"]},{"name":"ldr.x","pat":"1F111000010 iiiiiiiii pp nnnnn ttttt","f":"F:Z t:R n:XS i:S p:U","class":"mem","arm":"LDUR_32_ldst_unscaled LDUR_64_ldst_unscaled LDR_32_ldst_immpost LDR_64_ldst_immpost LDR_32_ldst_immpre LDR_64_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => ldr {t}, [{n}], #{i}","p=3 => ldr {t}, [{n}, #{i}]!","p=0 i=0 => ldur {t}, [{n}]","p=0 => ldur {t}, [{n}, #{i}]","p=0 => ldr {t}, [{n}, #{i:unscaled}]"]},{"name":"ldr.r","pat":"1F111000011 mmmmm ooo S 10 nnnnn ttttt","f":"F:Z t:R n:XS m:X o:U S:U","class":"mem","arm":"LDR_32_ldst_regoff LDR_64_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => ldr {t}, [{n}, {m}]","o=3 S=1 => ldr {t}, [{n}, {m}, lsl #{S:log2}]","o=7 S=0 => ldr {t}, [{n}, {m}, sxtx]","o=7 S=1 => ldr {t}, [{n}, {m}, sxtx #{S:log2}]","S=0 => ldr {t}, [{n}, {m:w}, {o:extw}]","S=1 => ldr {t}, [{n}, {m:w}, {o:extw} #{S:log2}]"]},{"name":"ldrb.i","pat":"0011100101 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"LDRB_32_ldst_pos","asm":["i=0 => ldrb {t}, [{n}]","=> ldrb {t}, [{n}, #{i}]"]},{"name":"ldrb.x","pat":"00111000010 iiiiiiiii pp nnnnn ttttt","f":"t:W n:XS i:S p:U","class":"mem","arm":"LDURB_32_ldst_unscaled LDRB_32_ldst_immpost LDRB_32_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => ldrb {t}, [{n}], #{i}","p=3 => ldrb {t}, [{n}, #{i}]!","p=0 i=0 => ldurb {t}, [{n}]","p=0 => ldurb {t}, [{n}, #{i}]","p=0 => ldrb {t}, [{n}, #{i:unscaled}]"]},{"name":"ldrb.r","pat":"00111000011 mmmmm ooo S 10 nnnnn ttttt","f":"t:W n:XS m:X o:U S:U","class":"mem","arm":"LDRB_32B_ldst_regoff LDRB_32BL_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => ldrb {t}, [{n}, {m}]","o=3 S=1 => ldrb {t}, [{n}, {m}, lsl #0]","o=7 S=0 => ldrb {t}, [{n}, {m}, sxtx]","o=7 S=1 => ldrb {t}, [{n}, {m}, sxtx #0]","S=0 => ldrb {t}, [{n}, {m:w}, {o:extw}]","S=1 => ldrb {t}, [{n}, {m:w}, {o:extw} #0]"]},{"name":"ldrh.i","pat":"0111100101 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"LDRH_32_ldst_pos","asm":["i=0 => ldrh {t}, [{n}]","=> ldrh {t}, [{n}, #{i:x2}]"]},{"name":"ldrsw.i","pat":"1011100110 iiiiiiiiiiii nnnnn ttttt","f":"t:X n:XS i:U","class":"mem","arm":"LDRSW_64_ldst_pos","asm":["i=0 => ldrsw {t}, [{n}]","=> ldrsw {t}, [{n}, #{i:x4}]"]},{"name":"str.i","pat":"1F11100100 iiiiiiiiiiii nnnnn ttttt","f":"F:Z t:R n:XS i:U","class":"mem","arm":"STR_32_ldst_pos STR_64_ldst_pos","asm":["i=0 => str {t}, [{n}]","=> str {t}, [{n}, #{i:scaled}]"]},{"name":"str.x","pat":"1F111000000 iiiiiiiii pp nnnnn ttttt","f":"F:Z t:R n:XS i:S p:U","class":"mem","arm":"STUR_32_ldst_unscaled STUR_64_ldst_unscaled STR_32_ldst_immpost STR_64_ldst_immpost STR_32_ldst_immpre STR_64_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => str {t}, [{n}], #{i}","p=3 => str {t}, [{n}, #{i}]!","p=0 i=0 => stur {t}, [{n}]","p=0 => stur {t}, [{n}, #{i}]","p=0 => str {t}, [{n}, #{i:unscaled}]"]},{"name":"str.r","pat":"1F111000001 mmmmm ooo S 10 nnnnn ttttt","f":"F:Z t:R n:XS m:X o:U S:U","class":"mem","arm":"STR_32_ldst_regoff STR_64_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => str {t}, [{n}, {m}]","o=3 S=1 => str {t}, [{n}, {m}, lsl #{S:log2}]","o=7 S=0 => str {t}, [{n}, {m}, sxtx]","o=7 S=1 => str {t}, [{n}, {m}, sxtx #{S:log2}]","S=0 => str {t}, [{n}, {m:w}, {o:extw}]","S=1 => str {t}, [{n}, {m:w}, {o:extw} #{S:log2}]"]},{"name":"strb.i","pat":"0011100100 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"STRB_32_ldst_pos","asm":["i=0 => strb {t}, [{n}]","=> strb {t}, [{n}, #{i}]"]},{"name":"strb.x","pat":"00111000000 iiiiiiiii pp nnnnn ttttt","f":"t:W n:XS i:S p:U","class":"mem","arm":"STURB_32_ldst_unscaled STRB_32_ldst_immpost STRB_32_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => strb {t}, [{n}], #{i}","p=3 => strb {t}, [{n}, #{i}]!","p=0 i=0 => sturb {t}, [{n}]","p=0 => sturb {t}, [{n}, #{i}]","p=0 => strb {t}, [{n}, #{i:unscaled}]"]},{"name":"strb.r","pat":"00111000001 mmmmm ooo S 10 nnnnn ttttt","f":"t:W n:XS m:X o:U S:U","class":"mem","arm":"STRB_32B_ldst_regoff STRB_32BL_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => strb {t}, [{n}, {m}]","o=3 S=1 => strb {t}, [{n}, {m}, lsl #0]","o=7 S=0 => strb {t}, [{n}, {m}, sxtx]","o=7 S=1 => strb {t}, [{n}, {m}, sxtx #0]","S=0 => strb {t}, [{n}, {m:w}, {o:extw}]","S=1 => strb {t}, [{n}, {m:w}, {o:extw} #0]"]},{"name":"strh.i","pat":"0111100100 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"STRH_32_ldst_pos","asm":["i=0 => strh {t}, [{n}]","=> strh {t}, [{n}, #{i:x2}]"]},{"name":"ldp","pat":"F010100pp1 iiiiiii aaaaa nnnnn ttttt","f":"F:Z t:R a:R n:XS i:S p:U","class":"mem","arm":"LDP_32_ldstpair_post LDP_64_ldstpair_post LDP_32_ldstpair_off LDP_64_ldstpair_off LDP_32_ldstpair_pre LDP_64_ldstpair_pre","where":"p=1,2,3","undef":["t=@a","p!=2 n=@t n!=31","p!=2 n=@a n!=31"],"asm":["p=2 i=0 => ldp {t}, {a}, [{n}]","p=2 => ldp {t}, {a}, [{n}, #{i:scaled}]","p=1 => ldp {t}, {a}, [{n}], #{i:scaled}","p=3 => ldp {t}, {a}, [{n}, #{i:scaled}]!"]},{"name":"stp","pat":"F010100pp0 iiiiiii aaaaa nnnnn ttttt","f":"F:Z t:R a:R n:XS i:S p:U","class":"mem","arm":"STP_32_ldstpair_post STP_64_ldstpair_post STP_32_ldstpair_off STP_64_ldstpair_off STP_32_ldstpair_pre STP_64_ldstpair_pre","where":"p=1,2,3","undef":["p!=2 n=@t n!=31","p!=2 n=@a n!=31"],"asm":["p=2 i=0 => stp {t}, {a}, [{n}]","p=2 => stp {t}, {a}, [{n}, #{i:scaled}]","p=1 => stp {t}, {a}, [{n}], #{i:scaled}","p=3 => stp {t}, {a}, [{n}, #{i:scaled}]!"]},{"name":"ldp.d+","pat":"0110110011 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"LDP_D_ldstpair_post","undef":["t=@a"],"asm":["=> ldp {t}, {a}, [{n}], #{i:x8}"]},{"name":"ldp.d","pat":"0110110101 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"LDP_D_ldstpair_off","undef":["t=@a"],"asm":["i=0 => ldp {t}, {a}, [{n}]","=> ldp {t}, {a}, [{n}, #{i:x8}]"]},{"name":"stp.d","pat":"0110110100 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"STP_D_ldstpair_off","asm":["i=0 => stp {t}, {a}, [{n}]","=> stp {t}, {a}, [{n}, #{i:x8}]"]},{"name":"stp.d!","pat":"0110110110 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"STP_D_ldstpair_pre","asm":["=> stp {t}, {a}, [{n}, #{i:x8}]!"]},{"name":"add.v","pat":"0 q 001110 zz 1 mmmmm 100001 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"ADD_asimdsame_only","undef":["q=0 z=3"],"asm":["=> add {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"sub.v","pat":"0 q 101110 zz 1 mmmmm 100001 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"SUB_asimdsame_only","undef":["q=0 z=3"],"asm":["=> sub {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"cmeq.v","pat":"0 q 101110 zz 1 mmmmm 100011 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"CMEQ_asimdsame_only","undef":["q=0 z=3"],"asm":["=> cmeq {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"cmge.v","pat":"0 q 001110 zz 1 mmmmm 001111 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"CMGE_asimdsame_only","undef":["q=0 z=3"],"asm":["=> cmge {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"cmeq.0","pat":"0 q 001110 zz 100000100110 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","arm":"CMEQ_asimdmisc_Z","undef":["q=0 z=3"],"asm":["=> cmeq {d}.{T}, {n}.{T}, #0"]},{"name":"cmge.0","pat":"0 q 101110 zz 100000100010 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","arm":"CMGE_asimdmisc_Z","undef":["q=0 z=3"],"asm":["=> cmge {d}.{T}, {n}.{T}, #0"]},{"name":"abs.v","pat":"0 q 001110 zz 100000101110 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","arm":"ABS_asimdmisc_R","undef":["q=0 z=3"],"asm":["=> abs {d}.{T}, {n}.{T}"]},{"name":"and.v","pat":"0 q 001110001 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"AND_asimdsame_only","asm":["=> and {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"bic.v","pat":"0 q 001110011 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"BIC_asimdsame_only","asm":["=> bic {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"orr.v","pat":"0 q 001110101 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"ORR_asimdsame_only","asm":["m=@n => mov {d}.{q:b}, {n}.{q:b}","=> orr {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"bit.v","pat":"0 q 101110101 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"BIT_asimdsame_only","asm":["=> bit {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"shl.v","pat":"0 q 0011110 iiiiiii 010101 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vint","arm":"SHL_asimdshf_R","asm":["=> shl {d}.{i:shT}, {n}.{i:shT}, #{i:shl}"]},{"name":"dup.g","pat":"0 q 001110000 iiiii 000011 nnnnn ddddd","f":"q:Q d:V n:W i:U","class":"vmove","arm":"DUP_asimdins_DR_r","asm":["=> dup {d}.{i:dupT}, {n:wx}"]},{"name":"dup.e","pat":"0 q 001110000 iiiii 000001 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vmove","arm":"DUP_asimdins_DV_v","asm":["=> dup {d}.{i:elT}, {n}.{i:el}[{i:idx}]"]},{"name":"ins.g","pat":"01001110000 iiiii 000111 nnnnn ddddd","f":"d:V i:U n:W","class":"vmove","arm":"INS_asimdins_IR_r","asm":["=> mov {d}.{i:el}[{i:idx}], {n:wx}","=> ins {d}.{i:el}[{i:idx}], {n:wx}"]},{"name":"movi.s","pat":"0 q 00111100000 iii 0 hh 0 01 iiiii ddddd","f":"q:Q d:V i:U h:U","class":"vmove","arm":"MOVI_asimdimm_L_sl","asm":["h=0 => movi {d}.{q:s}, #{i}","=> movi {d}.{q:s}, #{i}, lsl #{h:x8}"]},{"name":"movi.b","pat":"0 q 00111100000 iii 1110 01 iiiii ddddd","f":"q:Q d:V i:U","class":"vmove","arm":"MOVI_asimdimm_N_b","asm":["=> movi {d}.{q:b}, #{i}"]},{"name":"fmov.v","pat":"0 q 00111100000 iii 1111 01 iiiii ddddd","f":"q:Q d:V i:U","class":"vmove","arm":"FMOV_asimdimm_S_s","asm":["=> fmov {d}.{q:s}, #{i:fp8}"]},{"name":"fadd","pat":"0 q 0011100 s 1 mmmmm 110101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FADD_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fadd {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fsub","pat":"0 q 0011101 s 1 mmmmm 110101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FSUB_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fsub {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fmul","pat":"0 q 1011100 s 1 mmmmm 110111 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMUL_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmul {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fdiv","pat":"0 q 1011100 s 1 mmmmm 111111 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FDIV_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fdiv {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fcvtl","pat":"0 q 0011100 s 100001 011110 nnnnn ddddd","f":"q:Q s:U d:V n:V","class":"vfp","arm":"FCVTL_asimdmisc_L","asm":["s=1 q=0 => fcvtl {d}.2d, {n}.2s","s=1 q=1 => fcvtl2 {d}.2d, {n}.4s","s=0 q=0 => fcvtl {d}.4s, {n}.4h","s=0 q=1 => fcvtl2 {d}.4s, {n}.8h"]},{"name":"fcvtn","pat":"0 q 0011100 s 100001 011010 nnnnn ddddd","f":"q:Q s:U d:V n:V","class":"vfp","arm":"FCVTN_asimdmisc_N","asm":["s=1 q=0 => fcvtn {d}.2s, {n}.2d","s=1 q=1 => fcvtn2 {d}.4s, {n}.2d","s=0 q=0 => fcvtn {d}.4h, {n}.4s","s=0 q=1 => fcvtn2 {d}.8h, {n}.4s"]},{"name":"fmax","pat":"0 q 0011100 s 1 mmmmm 111101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMAX_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmax {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fmla","pat":"0 q 0011100 s 1 mmmmm 110011 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMLA_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmla {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fmls","pat":"0 q 0011101 s 1 mmmmm 110011 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMLS_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmls {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fabs","pat":"0 q 0011101 s 100000111110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FABS_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> fabs {d}.{T}, {n}.{T}"]},{"name":"fcmlt.0","pat":"0 q 0011101 s 100000111010 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FCMLT_asimdmisc_FZ","undef":["q=0 s=1"],"asm":["=> fcmlt {d}.{T}, {n}.{T}, #0.0"]},{"name":"fcvtzs","pat":"0 q 0011101 s 100001101110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FCVTZS_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> fcvtzs {d}.{T}, {n}.{T}"]},{"name":"frintn","pat":"0 q 0011100 s 100001100010 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FRINTN_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> frintn {d}.{T}, {n}.{T}"]},{"name":"fsqrt","pat":"0 q 1011101 s 100001111110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FSQRT_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> fsqrt {d}.{T}, {n}.{T}"]},{"name":"fmla.e","pat":"0 q 0011111 s L M mmmm 0001 H 0 nnnnn ddddd","f":"T:FARR d:V n:V M:VE","class":"vfp","arm":"FMLA_asimdelem_R_SD","undef":["q=0 s=1","s=1 L=1"],"asm":["=> fmla {d}.{T}, {n}.{T}, {M:lane}"]},{"name":"fmul.e","pat":"0 q 0011111 s L M mmmm 1001 H 0 nnnnn ddddd","f":"T:FARR d:V n:V M:VE","class":"vfp","arm":"FMUL_asimdelem_R_SD","undef":["q=0 s=1","s=1 L=1"],"asm":["=> fmul {d}.{T}, {n}.{T}, {M:lane}"]},{"name":"ld1","pat":"0 q 0011000100000 0 oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS","class":"vmem","arm":"LD1_asisdlse_R1_1v LD1_asisdlse_R2_2v LD1_asisdlse_R3_3v LD1_asisdlse_R4_4v","where":"o=7,10,6,2","asm":["=> ld1 {t:list}, [{n}]"]},{"name":"st1","pat":"0 q 0011000000000 0 oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS","class":"vmem","arm":"ST1_asisdlse_R1_1v ST1_asisdlse_R2_2v ST1_asisdlse_R3_3v ST1_asisdlse_R4_4v","where":"o=7,10,6,2","asm":["=> st1 {t:list}, [{n}]"]},{"name":"ld1+","pat":"0 q 001100110 mmmmm oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS m:X","class":"vmem","arm":"LD1_asisdlsep_R1_r1 LD1_asisdlsep_I1_i1 LD1_asisdlsep_R2_r2 LD1_asisdlsep_I2_i2 LD1_asisdlsep_R3_r3 LD1_asisdlsep_I3_i3 LD1_asisdlsep_R4_r4 LD1_asisdlsep_I4_i4","where":"o=7,10,6,2","asm":["m=31 => ld1 {t:list}, [{n}], #{m:post}","m!=31 => ld1 {t:list}, [{n}], {m}"]},{"name":"st1+","pat":"0 q 001100100 mmmmm oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS m:X","class":"vmem","arm":"ST1_asisdlsep_R1_r1 ST1_asisdlsep_I1_i1 ST1_asisdlsep_R2_r2 ST1_asisdlsep_I2_i2 ST1_asisdlsep_R3_r3 ST1_asisdlsep_I3_i3 ST1_asisdlsep_R4_r4 ST1_asisdlsep_I4_i4","where":"o=7,10,6,2","asm":["m=31 => st1 {t:list}, [{n}], #{m:post}","m!=31 => st1 {t:list}, [{n}], {m}"]},{"name":"ld1r","pat":"0 q 001101010 00000 110 0 zz nnnnn ttttt","f":"T:ARR t:V n:XS","class":"vmem","arm":"LD1R_asisdlso_R1","asm":["=> ld1r {t:list}, [{n}]"]},{"name":"ld1r+","pat":"0 q 001101110 mmmmm 110 0 zz nnnnn ttttt","f":"T:ARR t:V n:XS m:X","class":"vmem","arm":"LD1R_asisdlsop_R1_i LD1R_asisdlsop_RX1_r","asm":["m=31 => ld1r {t:list}, [{n}], #{m:post}","m!=31 => ld1r {t:list}, [{n}], {m}"]}]}};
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
    return /^[XWVD]/.test(k) ? [word, (v) => reg(k, v[l]), (s) => ({ [l]: readReg(k, s) })] : FILTERS.dec;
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

  // ---------------------------------------------------------------------------------------------- DOM
  const CSS = `
ilk-mc[enhanced]{--bg:#fbfaf7;--fg:#222;--mut:#777;--hl:#ffe58a;--bd:#d8d4c8;
 --alu:#1d4ed8;--logic:#7e22ce;--move:#0369a1;--branch:#c2410c;--mem:#15803d;--vint:#a16207;--vmove:#4d7c0f;--vfp:#be185d;--vmem:#0f766e;--data:#6b7280;--raw:#b91c1c;--err:#b91c1c;
 background:var(--bg);color:var(--fg);border:1px solid var(--bd);border-radius:6px;padding:.6em .8em;margin:.5em;line-height:1.45;font-size:14px;position:relative;overflow-x:auto}
@media (prefers-color-scheme:dark){ilk-mc[enhanced]{--bg:#16181c;--fg:#d6d6d6;--mut:#8a8f98;--hl:#5b4a00;--bd:#33373d;
 --alu:#7aa2ff;--logic:#c792ea;--move:#5cc8f0;--branch:#ff9966;--mem:#7fd27f;--vint:#e6c45c;--vmove:#a5d65a;--vfp:#ff7eb6;--vmem:#4fd1c5;--data:#9aa0a6;--raw:#ff6b6b;--err:#ff6b6b}}
ilk-mc[enhanced] .bar{display:flex;flex-wrap:wrap;gap:.4em;align-items:center;margin-bottom:.5em;font:12px system-ui,sans-serif;white-space:normal}
ilk-mc[enhanced] .bar button{font:inherit;color:var(--fg);background:transparent;border:1px solid var(--bd);border-radius:4px;padding:1px 7px;cursor:pointer}
ilk-mc[enhanced] .bar button[aria-pressed=true]{background:var(--hl)}
ilk-mc[enhanced] .bar .chip{border-color:currentColor;padding:0 6px}
ilk-mc[enhanced] .bar .chip.on{background:var(--hl)}
ilk-mc[enhanced] .bar .sep{flex:1}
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
ilk-mc[enhanced] .c-err{color:var(--err);text-decoration:wavy underline}
ilk-mc[enhanced] .dim{opacity:.28}
ilk-mc[enhanced] .hl{background:var(--hl)}
ilk-mc[enhanced] .flash{animation:ilkmcflash 1.2s ease-out}
@keyframes ilkmcflash{from{background:var(--hl);outline:2px solid var(--branch)}to{background:transparent;outline:0 solid transparent}}
ilk-mc[enhanced] ilk-note{display:block;white-space:pre-wrap;color:var(--mut);font-style:italic}
ilk-mc[enhanced] ilk-note:before{content:'// '}
ilk-mc[enhanced] ilk-inv,ilk-mc[enhanced] ilk-region{display:block;color:var(--fg);background:color-mix(in srgb,var(--mem) 12%,transparent);border-left:3px solid var(--mem);padding-left:.5em;margin:1px 0;white-space:normal}
ilk-mc[enhanced] ilk-region{border-left-color:var(--vint);background:color-mix(in srgb,var(--vint) 12%,transparent)}
.ilk-tip{position:fixed;z-index:9;pointer-events:none;background:#111;color:#f2f2f2;border-radius:4px;padding:3px 8px;font:12px/1.4 ui-monospace,monospace;white-space:pre;box-shadow:0 2px 8px #0006;max-width:60ch}
.ilk-tip b{color:#ffd479}`;
  const CLASSNAME = { alu: 'alu', logic: 'logic', move: 'move/addr', branch: 'branch', mem: 'mem', vint: 'simd int', vmove: 'simd move', vfp: 'simd fp', vmem: 'simd mem', data: 'data', raw: 'raw' };

  function ensureCss() {
    if (document.getElementById('ilk-mc-css')) return;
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
      this.model = analyze(items, this.T);
      this.focusCls = null; this.back = [];
      this.setAttribute('enhanced', '');
      ensureCss();
      this.build();
    }
    build() {
      const { rows } = this.model;
      this.textContent = '';
      const bar = el('div', 'bar');
      this.bGut = el('button', null, 'offset + hex'); this.bGut.title = 'Show each word\'s byte offset and raw hex in a gutter';
      this.bGut.onclick = () => { const on = this.toggleAttribute('data-gutter'); this.bGut.setAttribute('aria-pressed', on); };
      this.bGut.setAttribute('aria-pressed', 'false');
      this.bBack = el('button', null, '↩ back'); this.bBack.title = 'Return to where you jumped from'; this.bBack.disabled = true;
      this.bBack.onclick = () => { const p = this.back.pop(); if (p) this.go(p, true); this.bBack.disabled = !this.back.length; };
      bar.append(this.bGut, this.bBack, el('span', 'sep'));
      const seen = new Set(rows.filter((r) => r.cls).map((r) => r.cls));
      for (const c of [...this.T.classes, 'data', 'raw']) {
        if (!seen.has(c)) continue;
        const b = el('button', 'chip', CLASSNAME[c] || c); b.style.color = 'var(--' + c + ')'; b.dataset.cls = c;
        b.title = 'Focus this class'; b.onclick = () => this.focus(c); bar.append(b);
      }
      this.append(bar);
      this.rowEl = new Map(); this.labEl = new Map(); this.refs = new Map();
      for (const r of rows) this.append(this.makeRow(r));
      this.tip = el('div', 'ilk-tip'); this.tip.hidden = true; this.append(this.tip);
      this.addEventListener('mousemove', (ev) => this.hover(ev));
      this.addEventListener('mouseleave', () => { this.tip.hidden = true; });
      this.addEventListener('click', (ev) => this.click(ev));
    }
    makeRow(r) {
      if (r.k === 'el') {
        const x = document.createElement(r.tag);
        for (const [a, v] of r.attrs) x.setAttribute(a, v);
        x.textContent = r.text; return x;
      }
      if (r.k === 'gen') return el('div', 'gen', r.text);
      const row = el('div', 'row');
      if (r.k === 'label') {
        const l = el('span', 'lab', r.name + ':'); l.dataset.label = r.name; row.append(l); this.labEl.set(r.name, row); row.dataset.label = r.name; return row;
      }
      row.classList.add('ln', 'c-' + r.cls); row.style.setProperty('--cc', 'var(--' + r.cls + ')'); row.dataset.i = r.idx; row.dataset.cls = r.cls;
      this.rowEl.set(r.idx, row);
      if (r.err) { row.append(el('span', null, r.s)); row.title = r.err; return row; }
      row.append(el('span', 'g', '+0x' + (r.idx * 4).toString(16).padStart(4, '0') + '  ' + hex8(r.word)));
      const sp = r.s.indexOf(' ');
      row.append(el('span', 'op', sp < 0 ? r.s : r.s.slice(0, sp)));
      for (const part of sp < 0 ? [] : r.s.slice(sp).split(/(#?-?\b0x[0-9a-f]+\b|#-?[0-9.]+|\bL[0-9]+\b)/)) {
        if (!part) continue;
        const link = r.e && this.model.labels.has(part);
        const s = el('span', link ? 'lnk' : /^#|^0x/.test(part) ? 'num' : null, part);
        if (link) { s.dataset.go = part; (this.refs.get(part) || this.refs.set(part, []).get(part)).push(row); }
        row.append(s);
      }
      return row;
    }
    focus(c) {
      this.focusCls = this.focusCls === c ? null : c;
      for (const row of this.rowEl.values()) row.classList.toggle('dim', !!this.focusCls && row.dataset.cls !== this.focusCls);
      for (const b of this.querySelectorAll('.chip')) b.classList.toggle('on', b.dataset.cls === this.focusCls);
    }
    go(row, quiet) {
      row.scrollIntoView({ block: 'center', behavior: 'smooth' });
      row.classList.remove('flash'); void row.offsetWidth; row.classList.add('flash');
    }
    click(ev) {
      const t = ev.target.closest('[data-go],[data-label]');
      if (!t || !this.contains(t)) return;
      if (t.dataset.go) {                       // a branch: jump to the label
        const dst = this.labEl.get(t.dataset.go); if (!dst) return;
        this.back.push(t.closest('.row')); this.bBack.disabled = false; this.go(dst);
      } else {                                  // a label: light up everything that branches to it
        const rs = this.refs.get(t.dataset.label) || [], on = !rs.length || !rs[0].classList.contains('hl');
        for (const r of rs) r.classList.toggle('hl', on);
        t.closest('.row').classList.toggle('hl', on);
      }
    }
    hover(ev) {
      const row = ev.target.closest && ev.target.closest('.ln');
      if (!row || !this.contains(row)) { this.tip.hidden = true; return; }
      const r = this.model.rows.find((x) => x.k === 'w' && x.idx === +row.dataset.i);
      const tip = this.tip;
      tip.textContent = '';
      if (r.err) tip.append(r.err);
      else {
        tip.append('+0x' + (r.idx * 4).toString(16).padStart(4, '0') + '   0x' + hex8(r.word) + '\n', el('b', null, r.what));
      }
      tip.hidden = false;
      const w = tip.offsetWidth, h = tip.offsetHeight;
      tip.style.left = Math.max(4, Math.min(ev.clientX + 14, innerWidth - w - 8)) + 'px';
      tip.style.top = (ev.clientY + 18 + h > innerHeight ? ev.clientY - h - 10 : ev.clientY + 18) + 'px';
    }
  };

  const api = { compile, analyze, spell, read, TABLES, IlkMc };
  if (typeof customElements !== 'undefined' && typeof document !== 'undefined') {
    if (TABLES) for (const k of Object.keys(TABLES)) TABLES[k].c = compile(TABLES[k]);
    if (!customElements.get('ilk-mc')) customElements.define('ilk-mc', IlkMc);
  } else if (typeof module !== 'undefined') {
    if (TABLES) for (const k of Object.keys(TABLES)) TABLES[k].c = compile(TABLES[k]);
    module.exports = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
