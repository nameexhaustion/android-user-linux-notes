---
devices: [TB522FU, PKM110]
component: Linux Unix sockets (SOCK_SEQPACKET)
status: observed
---

# lvcreate fails with "No buffer space available" (ENOBUFS) because large socket messages can't be queued

▤ Lenovo TB522FU · Snapdragon 8 Elite · Android kernel 6.6<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Android kernel 6.1

- **Symptom:** a program that sends large messages over a local socket fails with `ENOBUFS`, although
  memory is free. `lvcreate` on a disk image reported a write error that was really a failed 128 KiB
  read.
- **Cause:** probably fragmented memory: the kernel needs one contiguous block for each large message.
  This comes from reading the kernel's source and wasn't traced.
- **Fix:** partial. In the program: send at most 64 KiB per message, always or after an `ENOBUFS`. The
  smaller size was tested on the socket, not with `lvcreate`.

## What to do

- **Send 64 KiB or less per message.** Sizes up to 80 KiB passed every test here.
- **Or split only after a failure.** On `ENOBUFS`, send the same range again in pieces of 64 KiB. Don't advance the
  file offset for the part that failed. This wasn't built or tested.
- **`SO_SNDBUF` doesn't help.** On the PKM110 the limit stayed the same at every setting.

## How to check

Queue many messages at once on a Unix `SOCK_SEQPACKET` socket. One at a time rarely fails. For LVM,
`lvcreate -vvvv` shows the first real error, here `Device read error 105 offset 0 len 131072`. Error 105 is
`ENOBUFS`.

## Details

| Message size | Sent out of 200 queued, three rounds |
|---|---|
| 32–80 KiB | 200, 200, 200 |
| 100 KiB | 9, 10, 20 |
| 124 KiB | 10, 10, 175 |

With only one message in flight, 2 of 3,900 failed, over all sizes. The block one message frees is probably used again for the
next, so a simple test that sends and receives in turn hides the fault.

The limit differs between devices and may move with how fragmented the memory is. On the PKM110, after 14 days without a restart,
messages of 131,152 bytes passed 50 of 50 times, and those of 147,456 bytes and more failed. An ARM64 virtual machine passed
2 MiB in 50 of 50.

There is also a fixed limit. On an OPPO PKM110 with kernel 6.1, no message above about 132 KB could be sent, at any
time. One of 128 KiB plus a small header worked. The error number wasn't recorded.

## Tested on

- ▤ Lenovo TB522FU, 22 December 2026. `lvcreate` failed twice, on a disk image served to the Linux environment over such a
  socket. `pvcreate` and `vgcreate` had worked on it. No physical USB drive was involved.
- 📱 OPPO PKM110, 21 November 2026, with a socket test only.

**Also searched as:** fragmentation · contiguous memory
