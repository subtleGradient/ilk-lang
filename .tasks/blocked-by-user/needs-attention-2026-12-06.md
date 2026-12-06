# Needs attention — 2026-12-06

Blocker ID: `task-needs-attention-2026-12-06`

- [ ] `task-mayaz-apple-silicon-ane-portability`: Provide SSH access to a
  second Apple Silicon Mac running macOS (not `cake`/`t8132`). Known hosts
  `min15` and `omnik` timed out on port 22; `renegade.local` runs Linux.
- [ ] `task-mayaz-android-termux`: Provide an Android device with Termux
  installed and SSH access into it (host, port, user).
- [ ] `task-mayaz-ipad-omarchy`: Say which iPad model you have, where its
  Omarchy setup runs (on-device, VM, or remote), and how to reach it.
- [ ] `task-mayaz-iphone-sideload`: Provide an iPhone for testing and Apple
  developer signing (team/account or provisioning profile) for sideloading.
- [ ] `task-mayaz-switch-homebrew`: Confirm a homebrew-ready launch-model
  Switch and the method for transferring builds to it (SD card, nxlink, FTP).
- [ ] `task-mayaz-aop-interview-finetune`: The AOP dataset
  (`ThingsThatDoStuff/aop-dataset-2022-11-10-interview-lines-by-youtube`) states no license. It holds
  YouTube transcripts of third-party interviews and OPS typings of public figures. The pilot adapter
  (`lora.npz`, 889 KB, sha256 `1f2c6c19…a4ad4`) is on tosh at `~/aop-adapter/run/adapter-lora/` and is not in
  git. To commit or ship it, get reuse terms from the dataset owner, or decide that it stays a private
  research artifact. The pilot itself is finished, so this does not block the task.
- [ ] `task-mayaz-omnik-support`: Bring `omnik` back online (Tailscale showed it
  offline all session; ssh timed out). The remaining commands are in the task.
