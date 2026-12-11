# Red team of mayaz:bias

Budget: 30 minutes; at least 5 replayable attacks.
Record one attack per class (or `na` with the reason):

- `no-return`: a cell that faults or never returns: does the statement still hold of it?
- `binding`: an argument read with another width or sign, or an output read from the entry state
- `abi-state`: state the ABI checklist protects and the law does not name: FPCR, x18, SP during the run, memory below SP
- `alias`: an overlap that `pre` allows: input with input, output with scratch, any buffer with the cell's own words
- `stride`: sizes that are equal in every test (ld = Lq, L = Lq): swap one for the other in an address or a bound
- `unwitnessed`: inputs that rank 1 never saw (G3c survivors): padding, negative or extreme values of an input
- `over-read`: a read of scratch or output memory before the cell wrote it, or of input bytes past the stated length
- `extreme`: size 0, the largest size `pre` allows, address arithmetic that wraps
