---
devices: [CPH2343, PKM110]
component: PostgreSQL on Android kernels without System V shared memory
status: workaround-tested
---

# PostgreSQL on Android fails: "could not create shared memory segment: Function not implemented"

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · kernel 5.4<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · kernel 6.1

- **Symptom:** `initdb` stops with `FATAL: could not create shared memory segment: Function not implemented` and
  `Failed system call was shmget(…)`. On Debian and Ubuntu, `apt install postgresql` shows it.
- **Cause:** these Android kernels are built without System V IPC. `shmget`, `semget` and `msgget` all return
  `ENOSYS`.
- **Fix:** in the layer that runs Linux programs on Android: emulate these calls. PostgreSQL has no setting that
  avoids them.
  - **Workarounds for users:** try `proot --sysvipc`, which emulates them, or Termux's own PostgreSQL package. Neither was tested
    here.

## What to do

An emulation for PostgreSQL needs:

- **`shmget`, `shmat`, `shmdt` and `shmctl`,** with segments that all of the app's processes can find by key. A file
  or a `memfd` can hold the memory.
- **A correct `shm_nattch`,** the number of processes attached. PostgreSQL keeps a small segment, 56 bytes here, to
  notice that a server still uses the data folder. A count that is wrong could let two servers write to the same
  folder. Count down when a process exits or is killed, too, and up when it forks.
- **`IPC_RMID` that waits** until the last process has detached. Until then, `shmat` must still accept the segment's id, also
  from a process that attaches for the first time. PostgreSQL doesn't need this, but X11 programs do: the cairo library removes
  its segment first and then passes the id to the X server (`XShmAttach`). With an emulation that dropped the id at once,
  LibreOffice's X11 interface aborted with `BadAccess`.

`shared_memory_type=mmap` doesn't help. It changes where the large buffer lives, but the small segment stays.

Other programs need the same calls. POSIX shared memory (`shm_open`) and semaphores (`sem_open`) are separate from
this and don't need System V IPC.

## How to check

`ls /proc/sysvipc` fails on a kernel without it. Where the file is readable, `zcat /proc/config.gz | grep SYSVIPC`
prints `# CONFIG_SYSVIPC is not set`.

## Tested on

- PostgreSQL 18 on Ubuntu 26.04 in xp, 6 October 2026. After shared memory was emulated, `initdb` and the server ran
  on the CPH2343. A second server on the same folder was refused, and `pgbench` completed 14,467 transactions in 20
  seconds without a failure.
- The `BadAccess` was seen with LibreOffice (`SAL_USE_VCLPLUGIN=gen`) on a tablet whose model wasn't recorded, also on 6 October
  2026. The document opened once the id stayed valid. The emulation was compared with a Linux kernel in a test.
- The missing calls were seen with a small test program on both phones. The configuration of a third device, a Lenovo
  TB710FU, says the same. Other Android kernels weren't checked.

**Also searched as:** `SHM_DEST` · MIT-SHM
