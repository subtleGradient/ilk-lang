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
const TABLES = {"a64":{"ops":[{"name":"add.e","pat":"10001011001 mmmmm ooo iii nnnnn ddddd","f":"d:XS n:XS m:X o:U i:U","class":"alu","arm":"ADD_64_addsub_ext","undef":["i>4"],"asm":["d=31 o=3 i=0 => add {d}, {n}, {m}","n=31 o=3 i=0 => add {d}, {n}, {m}","d=31 o=3 => add {d}, {n}, {m}, lsl #{i}","n=31 o=3 => add {d}, {n}, {m}, lsl #{i}","i=0 => add {d}, {n}, {m}, {o:extx}","=> add {d}, {n}, {m}, {o:extx} #{i:amount}","i=0 => add {d}, {n}, {m:w}, {o:extw}","=> add {d}, {n}, {m:w}, {o:extw} #{i:amount}"]},{"name":"sub.e","pat":"11001011001 mmmmm ooo iii nnnnn ddddd","f":"d:XS n:XS m:X o:U i:U","class":"alu","arm":"SUB_64_addsub_ext","undef":["i>4"],"asm":["d=31 o=3 i=0 => sub {d}, {n}, {m}","n=31 o=3 i=0 => sub {d}, {n}, {m}","d=31 o=3 => sub {d}, {n}, {m}, lsl #{i}","n=31 o=3 => sub {d}, {n}, {m}, lsl #{i}","i=0 => sub {d}, {n}, {m}, {o:extx}","=> sub {d}, {n}, {m}, {o:extx} #{i:amount}","i=0 => sub {d}, {n}, {m:w}, {o:extw}","=> sub {d}, {n}, {m:w}, {o:extw} #{i:amount}"]},{"name":"add.r","pat":"F0001011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"alu","arm":"ADD_32_addsub_shift ADD_64_addsub_shift","undef":["h=3","F=0 i>31"],"asm":["h=0 i=0 => add {d}, {n}, {m}","=> add {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"sub.r","pat":"F1001011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"alu","arm":"SUB_32_addsub_shift SUB_64_addsub_shift","undef":["h=3","F=0 i>31"],"asm":["n=31 h=0 i=0 => neg {d}, {m}","n=31 => neg {d}, {m}, {h:shift} #{i}","h=0 i=0 => sub {d}, {n}, {m}","=> sub {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"subs.r","pat":"F1101011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"alu","arm":"SUBS_32_addsub_shift SUBS_64_addsub_shift","undef":["h=3","F=0 i>31"],"asm":["d=31 h=0 i=0 => cmp {n}, {m}","d=31 => cmp {n}, {m}, {h:shift} #{i}","n=31 h=0 i=0 => negs {d}, {m}","n=31 => negs {d}, {m}, {h:shift} #{i}","h=0 i=0 => subs {d}, {n}, {m}","=> subs {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"and.r","pat":"F0001010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"AND_32_log_shift AND_64_log_shift","undef":["F=0 i>31"],"asm":["h=0 i=0 => and {d}, {n}, {m}","=> and {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"ands.r","pat":"F1101010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"ANDS_32_log_shift ANDS_64_log_shift","undef":["F=0 i>31"],"asm":["d=31 h=0 i=0 => tst {n}, {m}","d=31 => tst {n}, {m}, {h:shift} #{i}","h=0 i=0 => ands {d}, {n}, {m}","=> ands {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"orr.r","pat":"F0101010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"ORR_32_log_shift ORR_64_log_shift","undef":["F=0 i>31"],"asm":["n=31 h=0 i=0 => mov {d}, {m}","h=0 i=0 => orr {d}, {n}, {m}","=> orr {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"orn.r","pat":"F0101010 hh 1 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"ORN_32_log_shift ORN_64_log_shift","undef":["F=0 i>31"],"asm":["n=31 h=0 i=0 => mvn {d}, {m}","n=31 => mvn {d}, {m}, {h:shift} #{i}","h=0 i=0 => orn {d}, {n}, {m}","=> orn {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"eor.r","pat":"F1001010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"F:Z d:R n:R m:R h:U i:U","class":"logic","arm":"EOR_32_log_shift EOR_64_log_shift","undef":["F=0 i>31"],"asm":["h=0 i=0 => eor {d}, {n}, {m}","=> eor {d}, {n}, {m}, {h:shift} #{i}"]},{"name":"add.i","pat":"F00100010 h iiiiiiiiiiii nnnnn ddddd","f":"F:Z d:RS n:RS i:U h:U","class":"alu","arm":"ADD_32_addsub_imm ADD_64_addsub_imm","asm":["d=31 i=0 h=0 => mov {d}, {n}","n=31 i=0 h=0 => mov {d}, {n}","=> add {d}, {n}, #{i:imm12}","h=1 => add {d}, {n}, #{i}, lsl #12"]},{"name":"sub.i","pat":"F10100010 h iiiiiiiiiiii nnnnn ddddd","f":"F:Z d:RS n:RS i:U h:U","class":"alu","arm":"SUB_32_addsub_imm SUB_64_addsub_imm","asm":["=> sub {d}, {n}, #{i:imm12}","h=1 => sub {d}, {n}, #{i}, lsl #12"]},{"name":"subs.i","pat":"F11100010 h iiiiiiiiiiii nnnnn ddddd","f":"F:Z d:R n:RS i:U h:U","class":"alu","arm":"SUBS_32S_addsub_imm SUBS_64S_addsub_imm","asm":["d=31 => cmp {n}, #{i:imm12}","d=31 h=1 => cmp {n}, #{i}, lsl #12","=> subs {d}, {n}, #{i:imm12}","h=1 => subs {d}, {n}, #{i}, lsl #12"]},{"name":"and.i","pat":"100100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","arm":"AND_64_log_imm","asm":["=> and {d}, {n}, #{r:mask}"]},{"name":"and.iw","pat":"0001001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:WS n:W r:U k:U","class":"logic","arm":"AND_32_log_imm","asm":["=> and {d}, {n}, #{r:mask}"]},{"name":"ands.i","pat":"111100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:X n:X N:U r:U k:U","class":"logic","arm":"ANDS_64S_log_imm","asm":["d=31 => tst {n}, #{r:mask}","=> ands {d}, {n}, #{r:mask}"]},{"name":"ands.iw","pat":"0111001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:W n:W r:U k:U","class":"logic","arm":"ANDS_32S_log_imm","asm":["d=31 => tst {n}, #{r:mask}","=> ands {d}, {n}, #{r:mask}"]},{"name":"orr.i","pat":"101100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","arm":"ORR_64_log_imm","asm":["n=31 => mov {d}, #{r:maskmov}","=> orr {d}, {n}, #{r:mask}"]},{"name":"orr.iw","pat":"0011001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:WS n:W r:U k:U","class":"logic","arm":"ORR_32_log_imm","asm":["n=31 => mov {d}, #{r:maskmov}","=> orr {d}, {n}, #{r:mask}"]},{"name":"eor.i","pat":"110100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","arm":"EOR_64_log_imm","asm":["=> eor {d}, {n}, #{r:mask}"]},{"name":"eor.iw","pat":"0101001000 rrrrrr kkkkkk nnnnn ddddd","f":"d:WS n:W r:U k:U","class":"logic","arm":"EOR_32_log_imm","asm":["=> eor {d}, {n}, #{r:mask}"]},{"name":"ubfm","pat":"F10100110F rrrrrr kkkkkk nnnnn ddddd","f":"F:Z d:R n:R r:U k:U","class":"logic","arm":"UBFM_32M_bitfield UBFM_64M_bitfield","where":"F=0,3","undef":["F=0 r>31","F=0 k>31"],"asm":["F=3 k=63 => lsr {d}, {n}, #{r}","F=0 k=31 => lsr {d}, {n}, #{r}","F=3 k!=63 r=@k+1 => lsl {d}, {n}, #{k:left}","F=0 k!=31 r=@k+1 => lsl {d}, {n}, #{k:left}","F=0 r=0 k=7 => uxtb {d}, {n}","F=0 r=0 k=15 => uxth {d}, {n}","k<@r => ubfiz {d}, {n}, #{r:lsb}, #{k:plus1}","=> ubfx {d}, {n}, #{r}, #{k:width}","=> ubfm {d}, {n}, #{r}, #{k}"]},{"name":"sbfm","pat":"F00100110F rrrrrr kkkkkk nnnnn ddddd","f":"F:Z d:R n:R r:U k:U","class":"logic","arm":"SBFM_32M_bitfield SBFM_64M_bitfield","where":"F=0,3","undef":["F=0 r>31","F=0 k>31"],"asm":["F=3 k=63 => asr {d}, {n}, #{r}","F=0 k=31 => asr {d}, {n}, #{r}","r=0 k=7 => sxtb {d}, {n:w}","r=0 k=15 => sxth {d}, {n:w}","F=3 r=0 k=31 => sxtw {d}, {n:w}","k<@r => sbfiz {d}, {n}, #{r:lsb}, #{k:plus1}","=> sbfx {d}, {n}, #{r}, #{k:width}","=> sbfm {d}, {n}, #{r}, #{k}"]},{"name":"lslv","pat":"F0011010110 mmmmm 001000 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"logic","arm":"LSLV_32_dp_2src LSLV_64_dp_2src","asm":["=> lsl {d}, {n}, {m}","=> lslv {d}, {n}, {m}"]},{"name":"lsrv","pat":"F0011010110 mmmmm 001001 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"logic","arm":"LSRV_32_dp_2src LSRV_64_dp_2src","asm":["=> lsr {d}, {n}, {m}","=> lsrv {d}, {n}, {m}"]},{"name":"asrv","pat":"F0011010110 mmmmm 001010 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"logic","arm":"ASRV_32_dp_2src ASRV_64_dp_2src","asm":["=> asr {d}, {n}, {m}","=> asrv {d}, {n}, {m}"]},{"name":"movz","pat":"110100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","arm":"MOVZ_64_movewide","asm":["i!=0 => mov {d}, #{i:wide}","h=0 => mov {d}, #{i}","h=0 => movz {d}, #{i}","=> movz {d}, #{i}, lsl #{h:x16}"]},{"name":"movz.w","pat":"0101001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","arm":"MOVZ_32_movewide","asm":["i!=0 => mov {d}, #{i:wide}","h=0 => mov {d}, #{i}","h=0 => movz {d}, #{i}","=> movz {d}, #{i}, lsl #{h:x16}"]},{"name":"movn","pat":"100100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","arm":"MOVN_64_movewide","asm":["i!=0 => mov {d}, #{i:notwide}","i=0 h=0 => mov {d}, #{i:notwide}","h=0 => movn {d}, #{i}","=> movn {d}, #{i}, lsl #{h:x16}"]},{"name":"movn.w","pat":"0001001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","arm":"MOVN_32_movewide","asm":["i!=0 i!=65535 => mov {d}, #{i:notwide}","i=0 h=0 => mov {d}, #{i:notwide}","h=0 => movn {d}, #{i}","=> movn {d}, #{i}, lsl #{h:x16}"]},{"name":"movk","pat":"111100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","arm":"MOVK_64_movewide","asm":["h=0 => movk {d}, #{i}","=> movk {d}, #{i}, lsl #{h:x16}"]},{"name":"movk.w","pat":"0111001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","arm":"MOVK_32_movewide","asm":["h=0 => movk {d}, #{i}","=> movk {d}, #{i}, lsl #{h:x16}"]},{"name":"madd","pat":"F0011011000 mmmmm 0 aaaaa nnnnn ddddd","f":"F:Z d:R n:R m:R a:R","class":"alu","arm":"MADD_32A_dp_3src MADD_64A_dp_3src","asm":["a=31 => mul {d}, {n}, {m}","=> madd {d}, {n}, {m}, {a}"]},{"name":"msub","pat":"F0011011000 mmmmm 1 aaaaa nnnnn ddddd","f":"F:Z d:R n:R m:R a:R","class":"alu","arm":"MSUB_32A_dp_3src MSUB_64A_dp_3src","asm":["a=31 => mneg {d}, {n}, {m}","=> msub {d}, {n}, {m}, {a}"]},{"name":"udiv","pat":"F0011010110 mmmmm 000010 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"alu","arm":"UDIV_32_dp_2src UDIV_64_dp_2src","asm":["=> udiv {d}, {n}, {m}"]},{"name":"sdiv","pat":"F0011010110 mmmmm 000011 nnnnn ddddd","f":"F:Z d:R n:R m:R","class":"alu","arm":"SDIV_32_dp_2src SDIV_64_dp_2src","asm":["=> sdiv {d}, {n}, {m}"]},{"name":"csel","pat":"F0011010100 mmmmm cccc 00 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSEL_32_condsel CSEL_64_condsel","asm":["=> csel {d}, {n}, {m}, {c}"]},{"name":"csinc","pat":"F0011010100 mmmmm cccc 01 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSINC_32_condsel CSINC_64_condsel","asm":["n=31 m=31 c<14 => cset {d}, {c:inv}","m=@n c<14 => cinc {d}, {n}, {c:inv}","=> csinc {d}, {n}, {m}, {c}"]},{"name":"csinv","pat":"F1011010100 mmmmm cccc 00 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSINV_32_condsel CSINV_64_condsel","asm":["n=31 m=31 c<14 => csetm {d}, {c:inv}","m=@n c<14 => cinv {d}, {n}, {c:inv}","=> csinv {d}, {n}, {m}, {c}"]},{"name":"csneg","pat":"F1011010100 mmmmm cccc 01 nnnnn ddddd","f":"F:Z d:R n:R m:R c:C","class":"alu","arm":"CSNEG_32_condsel CSNEG_64_condsel","asm":["m=@n c<14 => cneg {d}, {n}, {c:inv}","=> csneg {d}, {n}, {m}, {c}"]},{"name":"adr","pat":"0 ll 10000 iiiiiiiiiiiiiiiiiii ddddd","f":"d:X A:ADR","class":"move","arm":"ADR_only_pcreladdr","asm":["=> adr {d}, {A:to}"]},{"name":"b","pat":"000101 iiiiiiiiiiiiiiiiiiiiiiiiii","f":"i:B26","class":"branch","arm":"B_only_branch_imm","asm":["=> b {i:to}"]},{"name":"bl","pat":"100101 iiiiiiiiiiiiiiiiiiiiiiiiii","f":"i:B26","class":"branch","arm":"BL_only_branch_imm","asm":["=> bl {i:to}"]},{"name":"b.c","pat":"01010100 iiiiiiiiiiiiiiiiiii 0 cccc","f":"c:C i:B19","class":"branch","arm":"B_only_condbranch","asm":["=> b.{c} {i:to}"]},{"name":"cbz","pat":"F0110100 iiiiiiiiiiiiiiiiiii ttttt","f":"F:Z t:R i:B19","class":"branch","arm":"CBZ_32_compbranch CBZ_64_compbranch","asm":["=> cbz {t}, {i:to}"]},{"name":"cbnz","pat":"F0110101 iiiiiiiiiiiiiiiiiii ttttt","f":"F:Z t:R i:B19","class":"branch","arm":"CBNZ_32_compbranch CBNZ_64_compbranch","asm":["=> cbnz {t}, {i:to}"]},{"name":"tbz","pat":"b0110110 bbbbb iiiiiiiiiiiiii ttttt","f":"t:W b:U i:B14","class":"branch","arm":"TBZ_only_testbranch","asm":["=> tbz {t:bitreg}, #{b:bit}, {i:to}"]},{"name":"tbnz","pat":"b0110111 bbbbb iiiiiiiiiiiiii ttttt","f":"t:W b:U i:B14","class":"branch","arm":"TBNZ_only_testbranch","asm":["=> tbnz {t:bitreg}, #{b:bit}, {i:to}"]},{"name":"ret","pat":"1101011001011111000000 nnnnn 00000","f":"n:X","class":"branch","arm":"RET_64R_branch_reg","asm":["n=30 => ret","=> ret {n}"]},{"name":"svc","pat":"11010100000 iiiiiiiiiiiiiiii 00001","f":"i:U","class":"branch","arm":"SVC_EX_exception","asm":["=> svc #{i}"]},{"name":"ldr.i","pat":"1F11100101 iiiiiiiiiiii nnnnn ttttt","f":"F:Z t:R n:XS i:U","class":"mem","arm":"LDR_32_ldst_pos LDR_64_ldst_pos","asm":["i=0 => ldr {t}, [{n}]","=> ldr {t}, [{n}, #{i:scaled}]"]},{"name":"ldr.x","pat":"1F111000010 iiiiiiiii pp nnnnn ttttt","f":"F:Z t:R n:XS i:S p:U","class":"mem","arm":"LDUR_32_ldst_unscaled LDUR_64_ldst_unscaled LDR_32_ldst_immpost LDR_64_ldst_immpost LDR_32_ldst_immpre LDR_64_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => ldr {t}, [{n}], #{i}","p=3 => ldr {t}, [{n}, #{i}]!","p=0 i=0 => ldur {t}, [{n}]","p=0 => ldur {t}, [{n}, #{i}]","p=0 => ldr {t}, [{n}, #{i:unscaled}]"]},{"name":"ldr.r","pat":"1F111000011 mmmmm ooo S 10 nnnnn ttttt","f":"F:Z t:R n:XS m:X o:U S:U","class":"mem","arm":"LDR_32_ldst_regoff LDR_64_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => ldr {t}, [{n}, {m}]","o=3 S=1 => ldr {t}, [{n}, {m}, lsl #{S:log2}]","o=7 S=0 => ldr {t}, [{n}, {m}, sxtx]","o=7 S=1 => ldr {t}, [{n}, {m}, sxtx #{S:log2}]","S=0 => ldr {t}, [{n}, {m:w}, {o:extw}]","S=1 => ldr {t}, [{n}, {m:w}, {o:extw} #{S:log2}]"]},{"name":"ldrb.i","pat":"0011100101 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"LDRB_32_ldst_pos","asm":["i=0 => ldrb {t}, [{n}]","=> ldrb {t}, [{n}, #{i}]"]},{"name":"ldrb.x","pat":"00111000010 iiiiiiiii pp nnnnn ttttt","f":"t:W n:XS i:S p:U","class":"mem","arm":"LDURB_32_ldst_unscaled LDRB_32_ldst_immpost LDRB_32_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => ldrb {t}, [{n}], #{i}","p=3 => ldrb {t}, [{n}, #{i}]!","p=0 i=0 => ldurb {t}, [{n}]","p=0 => ldurb {t}, [{n}, #{i}]","p=0 => ldrb {t}, [{n}, #{i:unscaled}]"]},{"name":"ldrb.r","pat":"00111000011 mmmmm ooo S 10 nnnnn ttttt","f":"t:W n:XS m:X o:U S:U","class":"mem","arm":"LDRB_32B_ldst_regoff LDRB_32BL_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => ldrb {t}, [{n}, {m}]","o=3 S=1 => ldrb {t}, [{n}, {m}, lsl #0]","o=7 S=0 => ldrb {t}, [{n}, {m}, sxtx]","o=7 S=1 => ldrb {t}, [{n}, {m}, sxtx #0]","S=0 => ldrb {t}, [{n}, {m:w}, {o:extw}]","S=1 => ldrb {t}, [{n}, {m:w}, {o:extw} #0]"]},{"name":"ldrh.i","pat":"0111100101 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"LDRH_32_ldst_pos","asm":["i=0 => ldrh {t}, [{n}]","=> ldrh {t}, [{n}, #{i:x2}]"]},{"name":"ldrsw.i","pat":"1011100110 iiiiiiiiiiii nnnnn ttttt","f":"t:X n:XS i:U","class":"mem","arm":"LDRSW_64_ldst_pos","asm":["i=0 => ldrsw {t}, [{n}]","=> ldrsw {t}, [{n}, #{i:x4}]"]},{"name":"str.i","pat":"1F11100100 iiiiiiiiiiii nnnnn ttttt","f":"F:Z t:R n:XS i:U","class":"mem","arm":"STR_32_ldst_pos STR_64_ldst_pos","asm":["i=0 => str {t}, [{n}]","=> str {t}, [{n}, #{i:scaled}]"]},{"name":"str.x","pat":"1F111000000 iiiiiiiii pp nnnnn ttttt","f":"F:Z t:R n:XS i:S p:U","class":"mem","arm":"STUR_32_ldst_unscaled STUR_64_ldst_unscaled STR_32_ldst_immpost STR_64_ldst_immpost STR_32_ldst_immpre STR_64_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => str {t}, [{n}], #{i}","p=3 => str {t}, [{n}, #{i}]!","p=0 i=0 => stur {t}, [{n}]","p=0 => stur {t}, [{n}, #{i}]","p=0 => str {t}, [{n}, #{i:unscaled}]"]},{"name":"str.r","pat":"1F111000001 mmmmm ooo S 10 nnnnn ttttt","f":"F:Z t:R n:XS m:X o:U S:U","class":"mem","arm":"STR_32_ldst_regoff STR_64_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => str {t}, [{n}, {m}]","o=3 S=1 => str {t}, [{n}, {m}, lsl #{S:log2}]","o=7 S=0 => str {t}, [{n}, {m}, sxtx]","o=7 S=1 => str {t}, [{n}, {m}, sxtx #{S:log2}]","S=0 => str {t}, [{n}, {m:w}, {o:extw}]","S=1 => str {t}, [{n}, {m:w}, {o:extw} #{S:log2}]"]},{"name":"strb.i","pat":"0011100100 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"STRB_32_ldst_pos","asm":["i=0 => strb {t}, [{n}]","=> strb {t}, [{n}, #{i}]"]},{"name":"strb.x","pat":"00111000000 iiiiiiiii pp nnnnn ttttt","f":"t:W n:XS i:S p:U","class":"mem","arm":"STURB_32_ldst_unscaled STRB_32_ldst_immpost STRB_32_ldst_immpre","where":"p=0,1,3","undef":["p>0 n=@t n!=31"],"asm":["p=1 => strb {t}, [{n}], #{i}","p=3 => strb {t}, [{n}, #{i}]!","p=0 i=0 => sturb {t}, [{n}]","p=0 => sturb {t}, [{n}, #{i}]","p=0 => strb {t}, [{n}, #{i:unscaled}]"]},{"name":"strb.r","pat":"00111000001 mmmmm ooo S 10 nnnnn ttttt","f":"t:W n:XS m:X o:U S:U","class":"mem","arm":"STRB_32B_ldst_regoff STRB_32BL_ldst_regoff","undef":["o=0","o=1","o=4","o=5"],"asm":["o=3 S=0 => strb {t}, [{n}, {m}]","o=3 S=1 => strb {t}, [{n}, {m}, lsl #0]","o=7 S=0 => strb {t}, [{n}, {m}, sxtx]","o=7 S=1 => strb {t}, [{n}, {m}, sxtx #0]","S=0 => strb {t}, [{n}, {m:w}, {o:extw}]","S=1 => strb {t}, [{n}, {m:w}, {o:extw} #0]"]},{"name":"strh.i","pat":"0111100100 iiiiiiiiiiii nnnnn ttttt","f":"t:W n:XS i:U","class":"mem","arm":"STRH_32_ldst_pos","asm":["i=0 => strh {t}, [{n}]","=> strh {t}, [{n}, #{i:x2}]"]},{"name":"ldp","pat":"F010100pp1 iiiiiii aaaaa nnnnn ttttt","f":"F:Z t:R a:R n:XS i:S p:U","class":"mem","arm":"LDP_32_ldstpair_post LDP_64_ldstpair_post LDP_32_ldstpair_off LDP_64_ldstpair_off LDP_32_ldstpair_pre LDP_64_ldstpair_pre","where":"p=1,2,3","undef":["t=@a","p!=2 n=@t n!=31","p!=2 n=@a n!=31"],"asm":["p=2 i=0 => ldp {t}, {a}, [{n}]","p=2 => ldp {t}, {a}, [{n}, #{i:scaled}]","p=1 => ldp {t}, {a}, [{n}], #{i:scaled}","p=3 => ldp {t}, {a}, [{n}, #{i:scaled}]!"]},{"name":"stp","pat":"F010100pp0 iiiiiii aaaaa nnnnn ttttt","f":"F:Z t:R a:R n:XS i:S p:U","class":"mem","arm":"STP_32_ldstpair_post STP_64_ldstpair_post STP_32_ldstpair_off STP_64_ldstpair_off STP_32_ldstpair_pre STP_64_ldstpair_pre","where":"p=1,2,3","undef":["p!=2 n=@t n!=31","p!=2 n=@a n!=31"],"asm":["p=2 i=0 => stp {t}, {a}, [{n}]","p=2 => stp {t}, {a}, [{n}, #{i:scaled}]","p=1 => stp {t}, {a}, [{n}], #{i:scaled}","p=3 => stp {t}, {a}, [{n}, #{i:scaled}]!"]},{"name":"ldp.d+","pat":"0110110011 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"LDP_D_ldstpair_post","undef":["t=@a"],"asm":["=> ldp {t}, {a}, [{n}], #{i:x8}"]},{"name":"ldp.d","pat":"0110110101 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"LDP_D_ldstpair_off","undef":["t=@a"],"asm":["i=0 => ldp {t}, {a}, [{n}]","=> ldp {t}, {a}, [{n}, #{i:x8}]"]},{"name":"stp.d","pat":"0110110100 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"STP_D_ldstpair_off","asm":["i=0 => stp {t}, {a}, [{n}]","=> stp {t}, {a}, [{n}, #{i:x8}]"]},{"name":"stp.d!","pat":"0110110110 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","arm":"STP_D_ldstpair_pre","asm":["=> stp {t}, {a}, [{n}, #{i:x8}]!"]},{"name":"ldr.si","pat":"1011110101 iiiiiiiiiiii nnnnn ttttt","f":"t:SR n:XS i:U","class":"vmem","arm":"LDR_S_ldst_pos","asm":["i=0 => ldr {t}, [{n}]","=> ldr {t}, [{n}, #{i:x4}]"]},{"name":"ldr.s","pat":"10111100010 iiiiiiiii pp nnnnn ttttt","f":"t:SR n:XS i:S p:U","class":"vmem","arm":"LDUR_S_ldst_unscaled LDR_S_ldst_immpost LDR_S_ldst_immpre","where":"p=0,1,3","asm":["p=1 => ldr {t}, [{n}], #{i}","p=3 => ldr {t}, [{n}, #{i}]!","p=0 i=0 => ldur {t}, [{n}]","p=0 => ldur {t}, [{n}, #{i}]"]},{"name":"str.si","pat":"1011110100 iiiiiiiiiiii nnnnn ttttt","f":"t:SR n:XS i:U","class":"vmem","arm":"STR_S_ldst_pos","asm":["i=0 => str {t}, [{n}]","=> str {t}, [{n}, #{i:x4}]"]},{"name":"str.s","pat":"10111100000 iiiiiiiii pp nnnnn ttttt","f":"t:SR n:XS i:S p:U","class":"vmem","arm":"STUR_S_ldst_unscaled STR_S_ldst_immpost STR_S_ldst_immpre","where":"p=0,1,3","asm":["p=1 => str {t}, [{n}], #{i}","p=3 => str {t}, [{n}, #{i}]!","p=0 i=0 => stur {t}, [{n}]","p=0 => stur {t}, [{n}, #{i}]"]},{"name":"add.v","pat":"0 q 001110 zz 1 mmmmm 100001 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"ADD_asimdsame_only","undef":["q=0 z=3"],"asm":["=> add {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"sub.v","pat":"0 q 101110 zz 1 mmmmm 100001 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"SUB_asimdsame_only","undef":["q=0 z=3"],"asm":["=> sub {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"cmeq.v","pat":"0 q 101110 zz 1 mmmmm 100011 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"CMEQ_asimdsame_only","undef":["q=0 z=3"],"asm":["=> cmeq {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"cmge.v","pat":"0 q 001110 zz 1 mmmmm 001111 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","arm":"CMGE_asimdsame_only","undef":["q=0 z=3"],"asm":["=> cmge {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"cmeq.0","pat":"0 q 001110 zz 100000100110 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","arm":"CMEQ_asimdmisc_Z","undef":["q=0 z=3"],"asm":["=> cmeq {d}.{T}, {n}.{T}, #0"]},{"name":"cmge.0","pat":"0 q 101110 zz 100000100010 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","arm":"CMGE_asimdmisc_Z","undef":["q=0 z=3"],"asm":["=> cmge {d}.{T}, {n}.{T}, #0"]},{"name":"abs.v","pat":"0 q 001110 zz 100000101110 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","arm":"ABS_asimdmisc_R","undef":["q=0 z=3"],"asm":["=> abs {d}.{T}, {n}.{T}"]},{"name":"and.v","pat":"0 q 001110001 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"AND_asimdsame_only","asm":["=> and {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"bic.v","pat":"0 q 001110011 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"BIC_asimdsame_only","asm":["=> bic {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"orr.v","pat":"0 q 001110101 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"ORR_asimdsame_only","asm":["m=@n => mov {d}.{q:b}, {n}.{q:b}","=> orr {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"bit.v","pat":"0 q 101110101 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","arm":"BIT_asimdsame_only","asm":["=> bit {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"]},{"name":"shl.v","pat":"0 q 0011110 iiiiiii 010101 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vint","arm":"SHL_asimdshf_R","asm":["=> shl {d}.{i:shT}, {n}.{i:shT}, #{i:shl}"]},{"name":"ushll","pat":"0 q 1011110 iiiiiii 101001 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vint","arm":"USHLL_asimdshf_L","undef":["i<8","i>63"],"asm":["i=8 q=0 => uxtl {d}.8h, {n}.8b","i=8 q=1 => uxtl2 {d}.8h, {n}.16b","i=16 q=0 => uxtl {d}.4s, {n}.4h","i=16 q=1 => uxtl2 {d}.4s, {n}.8h","i=32 q=0 => uxtl {d}.2d, {n}.2s","i=32 q=1 => uxtl2 {d}.2d, {n}.4s","i>7 i<16 q=0 => ushll {d}.8h, {n}.{i:shT}, #{i:shl}","i>7 i<16 q=1 => ushll2 {d}.8h, {n}.{i:shT}, #{i:shl}","i>15 i<32 q=0 => ushll {d}.4s, {n}.{i:shT}, #{i:shl}","i>15 i<32 q=1 => ushll2 {d}.4s, {n}.{i:shT}, #{i:shl}","i>31 i<64 q=0 => ushll {d}.2d, {n}.{i:shT}, #{i:shl}","i>31 i<64 q=1 => ushll2 {d}.2d, {n}.{i:shT}, #{i:shl}"]},{"name":"sqxtun","pat":"0 q 101110 zz 100001001010 nnnnn ddddd","f":"q:Q z:U d:V n:V","class":"vint","arm":"SQXTUN_asimdmisc_N","undef":["z=3"],"asm":["z=0 q=0 => sqxtun {d}.8b, {n}.8h","z=0 q=1 => sqxtun2 {d}.16b, {n}.8h","z=1 q=0 => sqxtun {d}.4h, {n}.4s","z=1 q=1 => sqxtun2 {d}.8h, {n}.4s","z=2 q=0 => sqxtun {d}.2s, {n}.2d","z=2 q=1 => sqxtun2 {d}.4s, {n}.2d"]},{"name":"uqxtn","pat":"0 q 101110 zz 100001010010 nnnnn ddddd","f":"q:Q z:U d:V n:V","class":"vint","arm":"UQXTN_asimdmisc_N","undef":["z=3"],"asm":["z=0 q=0 => uqxtn {d}.8b, {n}.8h","z=0 q=1 => uqxtn2 {d}.16b, {n}.8h","z=1 q=0 => uqxtn {d}.4h, {n}.4s","z=1 q=1 => uqxtn2 {d}.8h, {n}.4s","z=2 q=0 => uqxtn {d}.2s, {n}.2d","z=2 q=1 => uqxtn2 {d}.4s, {n}.2d"]},{"name":"dup.g","pat":"0 q 001110000 iiiii 000011 nnnnn ddddd","f":"q:Q d:V n:W i:U","class":"vmove","arm":"DUP_asimdins_DR_r","asm":["=> dup {d}.{i:dupT}, {n:wx}"]},{"name":"dup.e","pat":"0 q 001110000 iiiii 000001 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vmove","arm":"DUP_asimdins_DV_v","asm":["=> dup {d}.{i:elT}, {n}.{i:el}[{i:idx}]"]},{"name":"ins.g","pat":"01001110000 iiiii 000111 nnnnn ddddd","f":"d:V i:U n:W","class":"vmove","arm":"INS_asimdins_IR_r","asm":["=> mov {d}.{i:el}[{i:idx}], {n:wx}","=> ins {d}.{i:el}[{i:idx}], {n:wx}"]},{"name":"movi.s","pat":"0 q 00111100000 iii 0 hh 0 01 iiiii ddddd","f":"q:Q d:V i:U h:U","class":"vmove","arm":"MOVI_asimdimm_L_sl","asm":["h=0 => movi {d}.{q:s}, #{i}","=> movi {d}.{q:s}, #{i}, lsl #{h:x8}"]},{"name":"movi.b","pat":"0 q 00111100000 iii 1110 01 iiiii ddddd","f":"q:Q d:V i:U","class":"vmove","arm":"MOVI_asimdimm_N_b","asm":["=> movi {d}.{q:b}, #{i}"]},{"name":"fmov.v","pat":"0 q 00111100000 iii 1111 01 iiiii ddddd","f":"q:Q d:V i:U","class":"vmove","arm":"FMOV_asimdimm_S_s","asm":["=> fmov {d}.{q:s}, #{i:fp8}"]},{"name":"fadd","pat":"0 q 0011100 s 1 mmmmm 110101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FADD_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fadd {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fsub","pat":"0 q 0011101 s 1 mmmmm 110101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FSUB_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fsub {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fmul","pat":"0 q 1011100 s 1 mmmmm 110111 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMUL_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmul {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fdiv","pat":"0 q 1011100 s 1 mmmmm 111111 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FDIV_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fdiv {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fcvtl","pat":"0 q 0011100 s 100001 011110 nnnnn ddddd","f":"q:Q s:U d:V n:V","class":"vfp","arm":"FCVTL_asimdmisc_L","asm":["s=1 q=0 => fcvtl {d}.2d, {n}.2s","s=1 q=1 => fcvtl2 {d}.2d, {n}.4s","s=0 q=0 => fcvtl {d}.4s, {n}.4h","s=0 q=1 => fcvtl2 {d}.4s, {n}.8h"]},{"name":"fcvtn","pat":"0 q 0011100 s 100001 011010 nnnnn ddddd","f":"q:Q s:U d:V n:V","class":"vfp","arm":"FCVTN_asimdmisc_N","asm":["s=1 q=0 => fcvtn {d}.2s, {n}.2d","s=1 q=1 => fcvtn2 {d}.4s, {n}.2d","s=0 q=0 => fcvtn {d}.4h, {n}.4s","s=0 q=1 => fcvtn2 {d}.8h, {n}.4s"]},{"name":"fmax","pat":"0 q 0011100 s 1 mmmmm 111101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMAX_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmax {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fmla","pat":"0 q 0011100 s 1 mmmmm 110011 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMLA_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmla {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fmls","pat":"0 q 0011101 s 1 mmmmm 110011 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","arm":"FMLS_asimdsame_only","undef":["q=0 s=1"],"asm":["=> fmls {d}.{T}, {n}.{T}, {m}.{T}"]},{"name":"fabs","pat":"0 q 0011101 s 100000111110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FABS_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> fabs {d}.{T}, {n}.{T}"]},{"name":"fcmlt.0","pat":"0 q 0011101 s 100000111010 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FCMLT_asimdmisc_FZ","undef":["q=0 s=1"],"asm":["=> fcmlt {d}.{T}, {n}.{T}, #0.0"]},{"name":"ucvtf.v","pat":"0 q 1011100 s 100001110110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"UCVTF_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> ucvtf {d}.{T}, {n}.{T}"]},{"name":"fcvtzs","pat":"0 q 0011101 s 100001101110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FCVTZS_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> fcvtzs {d}.{T}, {n}.{T}"]},{"name":"frintn","pat":"0 q 0011100 s 100001100010 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FRINTN_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> frintn {d}.{T}, {n}.{T}"]},{"name":"fsqrt","pat":"0 q 1011101 s 100001111110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","arm":"FSQRT_asimdmisc_R","undef":["q=0 s=1"],"asm":["=> fsqrt {d}.{T}, {n}.{T}"]},{"name":"fmla.e","pat":"0 q 0011111 s L M mmmm 0001 H 0 nnnnn ddddd","f":"T:FARR d:V n:V M:VE","class":"vfp","arm":"FMLA_asimdelem_R_SD","undef":["q=0 s=1","s=1 L=1"],"asm":["=> fmla {d}.{T}, {n}.{T}, {M:lane}"]},{"name":"fmul.e","pat":"0 q 0011111 s L M mmmm 1001 H 0 nnnnn ddddd","f":"T:FARR d:V n:V M:VE","class":"vfp","arm":"FMUL_asimdelem_R_SD","undef":["q=0 s=1","s=1 L=1"],"asm":["=> fmul {d}.{T}, {n}.{T}, {M:lane}"]},{"name":"ld1","pat":"0 q 0011000100000 0 oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS","class":"vmem","arm":"LD1_asisdlse_R1_1v LD1_asisdlse_R2_2v LD1_asisdlse_R3_3v LD1_asisdlse_R4_4v","where":"o=7,10,6,2","asm":["=> ld1 {t:list}, [{n}]"]},{"name":"st1","pat":"0 q 0011000000000 0 oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS","class":"vmem","arm":"ST1_asisdlse_R1_1v ST1_asisdlse_R2_2v ST1_asisdlse_R3_3v ST1_asisdlse_R4_4v","where":"o=7,10,6,2","asm":["=> st1 {t:list}, [{n}]"]},{"name":"ld1+","pat":"0 q 001100110 mmmmm oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS m:X","class":"vmem","arm":"LD1_asisdlsep_R1_r1 LD1_asisdlsep_I1_i1 LD1_asisdlsep_R2_r2 LD1_asisdlsep_I2_i2 LD1_asisdlsep_R3_r3 LD1_asisdlsep_I3_i3 LD1_asisdlsep_R4_r4 LD1_asisdlsep_I4_i4","where":"o=7,10,6,2","asm":["m=31 => ld1 {t:list}, [{n}], #{m:post}","m!=31 => ld1 {t:list}, [{n}], {m}"]},{"name":"st1+","pat":"0 q 001100100 mmmmm oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS m:X","class":"vmem","arm":"ST1_asisdlsep_R1_r1 ST1_asisdlsep_I1_i1 ST1_asisdlsep_R2_r2 ST1_asisdlsep_I2_i2 ST1_asisdlsep_R3_r3 ST1_asisdlsep_I3_i3 ST1_asisdlsep_R4_r4 ST1_asisdlsep_I4_i4","where":"o=7,10,6,2","asm":["m=31 => st1 {t:list}, [{n}], #{m:post}","m!=31 => st1 {t:list}, [{n}], {m}"]},{"name":"ld1r","pat":"0 q 001101010 00000 110 0 zz nnnnn ttttt","f":"T:ARR t:V n:XS","class":"vmem","arm":"LD1R_asisdlso_R1","asm":["=> ld1r {t:list}, [{n}]"]},{"name":"ld1r+","pat":"0 q 001101110 mmmmm 110 0 zz nnnnn ttttt","f":"T:ARR t:V n:XS m:X","class":"vmem","arm":"LD1R_asisdlsop_R1_i LD1R_asisdlsop_RX1_r","asm":["m=31 => ld1r {t:list}, [{n}], #{m:post}","m!=31 => ld1r {t:list}, [{n}], {m}"]}]},"wasm":{"wasm":true,"ops":[["00","unreachable","-","ctl"],["01","nop","-","ctl"],["02","block","bt","ctl"],["03","loop","bt","ctl"],["04","if","bt","ctl"],["05","else","-","ctl"],["0b","end","-","ctl"],["0c","br","l","ctl"],["0d","br_if","l","ctl"],["0e","br_table","lt","ctl"],["0f","return","-","ctl"],["10","call","f","ctl"],["11","call_indirect","ci","ctl"],["1a","drop","-","var"],["1b","select","-","var"],["1c","select","sel","var"],["20","local.get","loc","var"],["21","local.set","loc","var"],["22","local.tee","loc","var"],["23","global.get","glo","var"],["24","global.set","glo","var"],["25","table.get","tab","ref"],["26","table.set","tab","ref"],["28","i32.load","m2","mem"],["29","i64.load","m3","mem"],["2a","f32.load","m2","mem"],["2b","f64.load","m3","mem"],["2c","i32.load8_s","m0","mem"],["2d","i32.load8_u","m0","mem"],["2e","i32.load16_s","m1","mem"],["2f","i32.load16_u","m1","mem"],["30","i64.load8_s","m0","mem"],["31","i64.load8_u","m0","mem"],["32","i64.load16_s","m1","mem"],["33","i64.load16_u","m1","mem"],["34","i64.load32_s","m2","mem"],["35","i64.load32_u","m2","mem"],["36","i32.store","m2","mem"],["37","i64.store","m3","mem"],["38","f32.store","m2","mem"],["39","f64.store","m3","mem"],["3a","i32.store8","m0","mem"],["3b","i32.store16","m1","mem"],["3c","i64.store8","m0","mem"],["3d","i64.store16","m1","mem"],["3e","i64.store32","m2","mem"],["3f","memory.size","mem","mem"],["40","memory.grow","mem","mem"],["41","i32.const","i32","const"],["42","i64.const","i64","const"],["43","f32.const","f32","const"],["44","f64.const","f64","const"],["45","i32.eqz","-","cmp"],["46","i32.eq","-","cmp"],["47","i32.ne","-","cmp"],["48","i32.lt_s","-","cmp"],["49","i32.lt_u","-","cmp"],["4a","i32.gt_s","-","cmp"],["4b","i32.gt_u","-","cmp"],["4c","i32.le_s","-","cmp"],["4d","i32.le_u","-","cmp"],["4e","i32.ge_s","-","cmp"],["4f","i32.ge_u","-","cmp"],["50","i64.eqz","-","cmp"],["51","i64.eq","-","cmp"],["52","i64.ne","-","cmp"],["53","i64.lt_s","-","cmp"],["54","i64.lt_u","-","cmp"],["55","i64.gt_s","-","cmp"],["56","i64.gt_u","-","cmp"],["57","i64.le_s","-","cmp"],["58","i64.le_u","-","cmp"],["59","i64.ge_s","-","cmp"],["5a","i64.ge_u","-","cmp"],["5b","f32.eq","-","cmp"],["5c","f32.ne","-","cmp"],["5d","f32.lt","-","cmp"],["5e","f32.gt","-","cmp"],["5f","f32.le","-","cmp"],["60","f32.ge","-","cmp"],["61","f64.eq","-","cmp"],["62","f64.ne","-","cmp"],["63","f64.lt","-","cmp"],["64","f64.gt","-","cmp"],["65","f64.le","-","cmp"],["66","f64.ge","-","cmp"],["67","i32.clz","-","alu"],["68","i32.ctz","-","alu"],["69","i32.popcnt","-","alu"],["6a","i32.add","-","alu"],["6b","i32.sub","-","alu"],["6c","i32.mul","-","alu"],["6d","i32.div_s","-","alu"],["6e","i32.div_u","-","alu"],["6f","i32.rem_s","-","alu"],["70","i32.rem_u","-","alu"],["71","i32.and","-","alu"],["72","i32.or","-","alu"],["73","i32.xor","-","alu"],["74","i32.shl","-","alu"],["75","i32.shr_s","-","alu"],["76","i32.shr_u","-","alu"],["77","i32.rotl","-","alu"],["78","i32.rotr","-","alu"],["79","i64.clz","-","alu"],["7a","i64.ctz","-","alu"],["7b","i64.popcnt","-","alu"],["7c","i64.add","-","alu"],["7d","i64.sub","-","alu"],["7e","i64.mul","-","alu"],["7f","i64.div_s","-","alu"],["80","i64.div_u","-","alu"],["81","i64.rem_s","-","alu"],["82","i64.rem_u","-","alu"],["83","i64.and","-","alu"],["84","i64.or","-","alu"],["85","i64.xor","-","alu"],["86","i64.shl","-","alu"],["87","i64.shr_s","-","alu"],["88","i64.shr_u","-","alu"],["89","i64.rotl","-","alu"],["8a","i64.rotr","-","alu"],["8b","f32.abs","-","alu"],["8c","f32.neg","-","alu"],["8d","f32.ceil","-","alu"],["8e","f32.floor","-","alu"],["8f","f32.trunc","-","alu"],["90","f32.nearest","-","alu"],["91","f32.sqrt","-","alu"],["92","f32.add","-","alu"],["93","f32.sub","-","alu"],["94","f32.mul","-","alu"],["95","f32.div","-","alu"],["96","f32.min","-","alu"],["97","f32.max","-","alu"],["98","f32.copysign","-","alu"],["99","f64.abs","-","alu"],["9a","f64.neg","-","alu"],["9b","f64.ceil","-","alu"],["9c","f64.floor","-","alu"],["9d","f64.trunc","-","alu"],["9e","f64.nearest","-","alu"],["9f","f64.sqrt","-","alu"],["a0","f64.add","-","alu"],["a1","f64.sub","-","alu"],["a2","f64.mul","-","alu"],["a3","f64.div","-","alu"],["a4","f64.min","-","alu"],["a5","f64.max","-","alu"],["a6","f64.copysign","-","alu"],["a7","i32.wrap_i64","-","conv"],["a8","i32.trunc_f32_s","-","conv"],["a9","i32.trunc_f32_u","-","conv"],["aa","i32.trunc_f64_s","-","conv"],["ab","i32.trunc_f64_u","-","conv"],["ac","i64.extend_i32_s","-","conv"],["ad","i64.extend_i32_u","-","conv"],["ae","i64.trunc_f32_s","-","conv"],["af","i64.trunc_f32_u","-","conv"],["b0","i64.trunc_f64_s","-","conv"],["b1","i64.trunc_f64_u","-","conv"],["b2","f32.convert_i32_s","-","conv"],["b3","f32.convert_i32_u","-","conv"],["b4","f32.convert_i64_s","-","conv"],["b5","f32.convert_i64_u","-","conv"],["b6","f32.demote_f64","-","conv"],["b7","f64.convert_i32_s","-","conv"],["b8","f64.convert_i32_u","-","conv"],["b9","f64.convert_i64_s","-","conv"],["ba","f64.convert_i64_u","-","conv"],["bb","f64.promote_f32","-","conv"],["bc","i32.reinterpret_f32","-","conv"],["bd","i64.reinterpret_f64","-","conv"],["be","f32.reinterpret_i32","-","conv"],["bf","f64.reinterpret_i64","-","conv"],["c0","i32.extend8_s","-","conv"],["c1","i32.extend16_s","-","conv"],["c2","i64.extend8_s","-","conv"],["c3","i64.extend16_s","-","conv"],["c4","i64.extend32_s","-","conv"],["d0","ref.null","ht","ref"],["d1","ref.is_null","-","ref"],["d2","ref.func","f","ref"],["fc00","i32.trunc_sat_f32_s","-","conv"],["fc01","i32.trunc_sat_f32_u","-","conv"],["fc02","i32.trunc_sat_f64_s","-","conv"],["fc03","i32.trunc_sat_f64_u","-","conv"],["fc04","i64.trunc_sat_f32_s","-","conv"],["fc05","i64.trunc_sat_f32_u","-","conv"],["fc06","i64.trunc_sat_f64_s","-","conv"],["fc07","i64.trunc_sat_f64_u","-","conv"],["fc08","memory.init","dm","mem"],["fc09","data.drop","d","mem"],["fc0a","memory.copy","mm","mem"],["fc0b","memory.fill","mem","mem"],["fc0c","table.init","et","ref"],["fc0d","elem.drop","e","ref"],["fc0e","table.copy","tt","ref"],["fc0f","table.grow","tab","ref"],["fc10","table.size","tab","ref"],["fc11","table.fill","tab","ref"],["fd00","v128.load","m4","simd"],["fd0b","v128.store","m4","simd"],["fd0c","v128.const","v16","simd"],["fd0f","i8x16.splat","-","simd"],["fd13","f32x4.splat","-","simd"],["fd1b","i32x4.extract_lane","ln","simd"],["fd1f","f32x4.extract_lane","ln","vfp"],["fd23","i8x16.eq","-","simd"],["fd24","i8x16.ne","-","simd"],["fd25","i8x16.lt_s","-","simd"],["fd26","i8x16.lt_u","-","simd"],["fd27","i8x16.gt_s","-","simd"],["fd28","i8x16.gt_u","-","simd"],["fd29","i8x16.le_s","-","simd"],["fd2a","i8x16.le_u","-","simd"],["fd2b","i8x16.ge_s","-","simd"],["fd2c","i8x16.ge_u","-","simd"],["fd4d","v128.not","-","simd"],["fd4e","v128.and","-","simd"],["fd4f","v128.andnot","-","simd"],["fd50","v128.or","-","simd"],["fd51","v128.xor","-","simd"],["fd53","v128.any_true","-","simd"],["fd5c","v128.load32_zero","m2","simd"],["fd62","i8x16.popcnt","-","simd"],["fd63","i8x16.all_true","-","simd"],["fd64","i8x16.bitmask","-","simd"],["fd66","i8x16.narrow_i16x8_u","-","simd"],["fd67","f32x4.ceil","-","vfp"],["fd68","f32x4.floor","-","vfp"],["fd69","f32x4.trunc","-","vfp"],["fd6a","f32x4.nearest","-","vfp"],["fd85","i16x8.narrow_i32x4_s","-","simd"],["fd89","i16x8.extend_low_i8x16_u","-","simd"],["fda9","i32x4.extend_low_i16x8_u","-","simd"],["fde0","f32x4.abs","-","vfp"],["fde1","f32x4.neg","-","vfp"],["fde3","f32x4.sqrt","-","vfp"],["fde4","f32x4.add","-","vfp"],["fde5","f32x4.sub","-","vfp"],["fde6","f32x4.mul","-","vfp"],["fde7","f32x4.div","-","vfp"],["fde8","f32x4.min","-","vfp"],["fde9","f32x4.max","-","vfp"],["fdea","f32x4.pmin","-","vfp"],["fdeb","f32x4.pmax","-","vfp"],["fdf8","i32x4.trunc_sat_f32x4_s","-","simd"],["fdfa","f32x4.convert_i32x4_s","-","simd"],["fdfb","f32x4.convert_i32x4_u","-","simd"]],"imm":{"-":"nothing","bt":"block type: 0x40 (nothing printed), a value type (`(result i32)`), or a type index as a signed LEB128 (`(type 3)`, then the type's params and results as wasm-tools prints them)","l":"a label depth, unsigned LEB128: `$L<n>` when it names a block of the function, the bare depth when it names the function's body","lt":"a vector of label depths, then the default: each as for l, separated by spaces","f":"a function index, unsigned LEB128","ci":"a type index, then a table index, each unsigned LEB128: `(type 2)` for table 0, `1 (type 2)` for table 1","sel":"a vector of value types: `(result i32)`","loc":"a local index, unsigned LEB128","glo":"a global index, unsigned LEB128","tab":"a table index, unsigned LEB128; printed even when 0","m0":"a memory argument, natural alignment 2^0: the alignment's log2 and the offset, each unsigned LEB128. `offset=N` when not 0, `align=N` (bytes) when not natural","m1":"as m0, natural alignment 2^1","m2":"as m0, natural alignment 2^2","m3":"as m0, natural alignment 2^3","m4":"as m0, natural alignment 2^4 (a v128)","mem":"a memory index, unsigned LEB128; only 0 is in the subset, and it is not printed","i32":"a signed LEB128 of at most 5 bytes, printed in signed decimal","i64":"a signed LEB128 of at most 10 bytes, printed in signed decimal","f32":"4 bytes, little-endian: the shortest decimal that reads back as the same float, `inf`, `-inf`, `nan`, `nan:0x...`","f64":"8 bytes, little-endian, printed as f32 is","v16":"16 bytes, the vector's lanes little-endian: printed `f32x4` and four numbers when the next instruction is of class vfp, else `i32x4` and four 8-digit hex words, as wasm-tools prints it; read from any of the six shapes","ln":"a lane index, one byte","ht":"a heap type byte: 0x70 `func`, 0x6f `extern`","dm":"a data index, then a memory index (0, not printed)","d":"a data index, unsigned LEB128","mm":"two memory indices (0 0, not printed)","et":"an element index, then a table index: `table.init 0 3` prints the table first, as wasm-tools does","e":"an element index, unsigned LEB128","tt":"two table indices, destination first; printed both"}}};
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
    return { wasm: true, byName, imm: T.imm, classes: ['ctl', 'var', 'mem', 'const', 'cmp', 'alu', 'conv', 'ref', 'simd', 'field'] };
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
    else if (k === 'v16') imm = tok.slice(1, 5).flatMap((w) => { const v = Number(w); return [v & 255, (v >>> 8) & 255, (v >>> 16) & 255, v >>> 24]; });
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
          r.what = op.name + (op.imm === '-' ? '' : '  (' + op.imm + ': ' + (T.imm[op.imm] || '') + ')') +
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

  // ---------------------------------------------------------------------------------------------- DOM
  const CSS = `
ilk-mc[enhanced]{--bg:#fbfaf7;--fg:#222;--mut:#777;--hl:#ffe58a;--bd:#d8d4c8;
 --alu:#1d4ed8;--logic:#7e22ce;--move:#0369a1;--branch:#c2410c;--mem:#15803d;--vint:#a16207;--vmove:#4d7c0f;--vfp:#be185d;--vmem:#0f766e;--data:#6b7280;--raw:#b91c1c;--err:#b91c1c;
 background:var(--bg);color:var(--fg);border:1px solid var(--bd);border-radius:6px;padding:.6em .8em;margin:.5em;line-height:1.45;font-size:14px;position:relative;overflow-x:auto}
@media (prefers-color-scheme:dark){ilk-mc[enhanced]{--bg:#16181c;--fg:#d6d6d6;--mut:#8a8f98;--hl:#5b4a00;--bd:#33373d;
 --alu:#7aa2ff;--logic:#c792ea;--move:#5cc8f0;--branch:#ff9966;--mem:#7fd27f;--vint:#e6c45c;--vmove:#a5d65a;--vfp:#ff7eb6;--vmem:#4fd1c5;--data:#9aa0a6;--raw:#ff6b6b;--err:#ff6b6b}}
ilk-mc[enhanced]{--ctl:var(--branch);--var:var(--move);--const:var(--vint);--cmp:var(--logic);--conv:var(--vfp);--ref:var(--vmem);--simd:var(--vfp);--field:var(--data)}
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
      if (r.wasm) return this.makeWasmRow(r);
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
    makeWasmRow(r) {
      const row = el('div', 'row ln c-' + r.cls);
      row.style.setProperty('--cc', 'var(--' + r.cls + ')'); row.dataset.i = r.idx; row.dataset.cls = r.cls;
      this.rowEl.set(r.idx, row);
      if (r.err) { row.append(el('span', null, r.s)); row.title = r.err; return row; }
      if (r.bytes) row.append(el('span', 'g', r.bytes.map((x) => x.toString(16).padStart(2, '0')).join(' ').padEnd(24) + ' '));
      if (r.def) { row.dataset.label = r.def; this.labEl.set(r.def, row); }
      for (const part of r.s.split(/(\$L\d+)/)) {
        if (!part) continue;
        if (/^\$L\d+$/.test(part)) {
          const key = r.fn + ':' + part, def = r.def === key;
          const s = el('span', def ? 'lab' : 'lnk', part);
          if (def) s.dataset.label = key; else { s.dataset.go = key; (this.refs.get(key) || this.refs.set(key, []).get(key)).push(row); }
          row.append(s);
        } else if (r.op && part.trimStart().startsWith(r.op)) {
          const lead = part.length - part.trimStart().length;
          row.append(part.slice(0, lead), el('span', 'op', r.op), part.slice(lead + r.op.length));
        } else row.append(part);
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
      else if (r.wasm) {
        if (r.bytes) tip.append(r.bytes.map((x) => x.toString(16).padStart(2, '0')).join(' ') + '\n');
        tip.append(el('b', null, r.what));
        if (!r.what && !r.bytes) { tip.hidden = true; return; }
      } else {
        tip.append('+0x' + (r.idx * 4).toString(16).padStart(4, '0') + '   0x' + hex8(r.word) + '\n', el('b', null, r.what));
      }
      tip.hidden = false;
      const w = tip.offsetWidth, h = tip.offsetHeight;
      tip.style.left = Math.max(4, Math.min(ev.clientX + 14, innerWidth - w - 8)) + 'px';
      tip.style.top = (ev.clientY + 18 + h > innerHeight ? ev.clientY - h - 10 : ev.clientY + 18) + 'px';
    }
  };

  const api = { compile, analyze, analyzeWasm, spell, read, TABLES, IlkMc };
  if (typeof customElements !== 'undefined' && typeof document !== 'undefined') {
    if (TABLES) for (const k of Object.keys(TABLES)) TABLES[k].c = compile(TABLES[k]);
    if (!customElements.get('ilk-mc')) customElements.define('ilk-mc', IlkMc);
  } else if (typeof module !== 'undefined') {
    if (TABLES) for (const k of Object.keys(TABLES)) TABLES[k].c = compile(TABLES[k]);
    module.exports = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
