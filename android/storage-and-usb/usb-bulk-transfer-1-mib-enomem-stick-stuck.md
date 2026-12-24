---
devices: [TB336FU]
component: Linux usbfs, USB mass storage
status: workaround-tested
---

# A 1 MiB USB transfer fails with ENOMEM, and the USB stick stops answering until it is replugged

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** a program that talks to a USB stick itself asks for 1 MiB in one `USBDEVFS_BULK` call and gets
  `ENOMEM`. After that every command to the stick times out.
- **Cause:** the kernel needs one unbroken piece of memory for the whole transfer, and usbfs also has a memory limit.
  Which of the two failed wasn't checked. The read command had already gone out, so the stick was probably still waiting to
  send its data.
- **Fix:** in the app: transfer at most 256 KiB per call, and allocate before sending the command.
  - **Workarounds for users:** unplug the stick and plug it in again.

## What to do

1. Split large reads and writes. Sizes up to 256 KiB worked:

   | Size per call | Read speed, two runs of 256 MiB |
   |---|---|
   | 64 KiB | 41.7 and 42.3 MB/s |
   | 256 KiB | 45.4 and 45.5 MB/s |
   | 1 MiB | Failed with `ENOMEM` both times |

2. Treat `ENOMEM` in the data stage as a broken conversation with the drive, not as a call to repeat.
3. Don't count on a reset. None of these brought the stick back:
   - the bulk-only reset with `CLEAR_HALT` on both endpoints
   - `USBDEVFS_RESET`
   - handing it back to the kernel with `USBDEVFS_CONNECT`: the storage driver came back, but no disk appeared
   - waiting 20 minutes

## Tested on

- ▤ Lenovo TB336FU, Android 15, on 28 November 2026, with one SanDisk Ultra T C at USB 2.0 speed. The call failed in both runs.
  The stick got stuck in the first. Other sticks and queued transfers (`USBDEVFS_SUBMITURB`) weren't tried.

## References

- Linux: [`do_proc_bulk`](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/usb/core/devio.c),
  which allocates the whole length with `kmalloc`

**Also searched as:** ETIMEDOUT · libusb · bulk-only transport · SCSI · `usbfs_memory_mb`
