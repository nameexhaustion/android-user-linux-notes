---
devices: [TB710FU]
component: FEX's seccomp emulation and address space limits
status: workaround-tested
---

# x86 Chrome runs only with `--no-sandbox` under FEX

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** x86 Chrome works under the FEX emulator with `--no-sandbox`. With its sandbox, pages fail with `V8
  process OOM` or hang.
- **Cause:** two things. FEX refuses `seccomp()` with `EINVAL` unless its configuration asks for it. And Chrome's
  sandbox limits the memory of each child process, but FEX's own reservations count towards that limit.
- **Fix:** both are needed. Set `"NeedsSeccomp": "1"` in FEX's `Config.json`. In FEX: keep the program's address space
  limits apart from FEX's own memory.

## What to do

**In the configuration.** The system-wide file is `/usr/share/fex-emu/Config.json`:

```json
{ "Config": { "NeedsSeccomp": "1" } }
```

Add the line to the settings already there. It can stay on for every program. `stat` and `getppid` took the same time
with it on and off, and so did a JavaScript loop. It also lets other x86 programs that install filters do so, such as
systemd services and `sshd`.

**In FEX.** Chrome's sandbox lowers `RLIMIT_AS` and `RLIMIT_DATA` in its child processes. V8 then can't reserve space
for its code, because FEX has already reserved much of it. xp's FEX records the values and reports them back to the
program, but doesn't enforce them on itself. The cost is that a program can't limit its own memory this way.

FEX itself is taking another road and making its own reservations smaller. FEX-2611 has a part of that
([#6020](https://github.com/FEX-Emu/FEX/pull/6020), [#6037](https://github.com/FEX-Emu/FEX/pull/6037)). Whether an
unmodified FEX-2611 runs Chrome's sandbox wasn't tested.

Don't browse the web with `--no-sandbox`. It removes the barrier between a harmful page and your files.

## How to check

Open `chrome://sandbox`. It should end with "You are adequately sandboxed" and list Seccomp-BPF with TSYNC.
`FEXGetConfig` prints the settings FEX uses.

## Tested on

- x86 Chrome 155 under FEX-2610 with the change above, in xp, 15 October 2026. The sandbox was reported as adequate
  without any flags, and WebGL2 ran on the GPU with it.
- The memory limits caused the recorded hang. The setting and the change were made together, so neither has a test of
  its own.
- Unmodified FEX, and ARM64 Linux outside Android, were not tested.

## See also

[Issue 2336](https://github.com/FEX-Emu/FEX/issues/2336) follows Chromium's sandbox under FEX.
