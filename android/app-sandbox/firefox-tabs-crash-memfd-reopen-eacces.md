---
devices: [TB710FU, TB522FU]
component: Android's SELinux policy for apps' memory files
status: workaround-tested
---

# Firefox's content processes crash in a loop in an Android app: reopening a memfd returns EACCES

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750<br>
▤ Lenovo TB522FU · Snapdragon 8 Elite · Adreno 830

- **Symptom:** Firefox for Linux, run inside an Android app, starts its content processes and they crash
  over and over.
- **Cause:** Firefox opens its shared memory a second time through `/proc/self/fd/<n>` to get a read-only
  copy. Android lets an app use its own memory files (`memfd_create`) but not open them again.
- **Fix:** in an app that hosts Linux programs: answer Firefox's reopen with a duplicate of the descriptor.
  In your own code: pass the descriptor on instead of reopening it.

## What to do

**In your own program,** hand over the descriptor itself, by inheritance or through a Unix socket
(`SCM_RIGHTS`).

**To host Firefox,** return a `dup` when the reopen of one of its memory files fails with `EACCES`. Their
names start with `mozilla-ipc`. The duplicate can still write, which a real read-only copy couldn't.

**Don't do this for every program.** Chrome checks that its copy can't write, so a duplicate crashes every
one of its child processes. Leave it the `EACCES`: Chrome then uses `/dev/shm`, which must exist.

## How to check

```sh
python3 -c 'import os; fd = os.memfd_create("test"); os.open(f"/proc/self/fd/{fd}", os.O_RDONLY)'
```

With this rule, Python ends with `PermissionError: [Errno 13]`. On ordinary Linux it prints nothing.

## Details

Android's policy gives apps `map`, `read` and `write` on their memory files, but not `open`. Reopening
failed for reading and for writing, and only `O_PATH` worked.

## Tested on

- ▤ Lenovo TB710FU, on 30 September 2026, with Firefox 157 and Chrome 154 for Linux, run by xp. The crash
  loop and both answers were seen there.
- ▤ Lenovo TB522FU, on 17 December 2026: the reopen test alone.

## References

- Android's policy: [`appdomain_tmpfs` in te_macros](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/public/te_macros).

**Also searched as:** content process crash
