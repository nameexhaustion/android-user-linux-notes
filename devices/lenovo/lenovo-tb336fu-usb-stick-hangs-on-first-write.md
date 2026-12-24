---
devices: [TB336FU]
component: USB mass storage through Android's USB host API
status: workaround-tested
---

# USB stick stops responding at the first write after an app crashed while using it

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** an app that drives a USB stick itself can read from it, but the first write hangs and
  the stick then stops responding.
- **Cause:** not isolated. It happened when the previous owner of the stick had exited uncleanly and
  the next one started with a mass storage class reset.
- **Fix:** in the app: release the drive cleanly, and after an unclean exit reset the USB port before the
  first command.
  - **Workarounds for users:** if a stick has stopped, unplug it and plug it in again. Then check the files on
    it, and keep a copy of anything important.

## What to do

These steps are for apps that send storage commands through Android's USB host API.

1. Finish and sync all writes, then release the interface before another process takes the drive.
2. If the previous owner died, reset the port (`USBDEVFS_RESET`) before you send any command. Use the mass
   storage class reset only if the port reset is refused. Linux's own `usb-storage` driver also resets the
   port first.
3. After the port reset, claim the interface again at once and select its alternate setting again. The reset drops your
   claim, and Linux's own storage driver may take the drive. Cancel and collect any requests that are still
   open before the reset.

xp works this way.

## Details

| How the drive was taken over | Hung at the first 512-byte write |
|---|---:|
| After an unclean exit, with a class reset | 3 of 4 |
| After a clean release, without a reset | 0 of 4 |
| After a killed session, with a port reset first | 0 of 11 |

The clean group went on to 59–662 writes. In the last group, files synced before the interruption kept
their checksums. That doesn't cover the sticks that hung: check those.

## Tested on

- ▤ Lenovo TB336FU, Android 15, 17 and 18 December 2026, with two SanDisk sticks formatted as FAT32.
- The version without the port reset wasn't run through the 11 trials again, so they don't prove that the
  port reset alone prevents the hang.
- A [third write that is slow but finishes](lenovo-tb336fu.md)
  is a different problem.

**Also searched as:** USB flash drive · mass storage reset
