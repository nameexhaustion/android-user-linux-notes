---
devices: [TB336FU, YLE-W09]
component: USB mass storage handed from an app back to Android
status: observed
---

# After an app has used a USB drive directly, Android's eject hangs or the drive can't be mounted

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** an app that drives a USB stick itself has given it back. On the Lenovo tablet, Android's eject then
  stays at "ejecting" for one to four minutes. On the Honor tablet, Android can't mount the stick.
- **Cause:** unknown on both.
- **Fix:** none known.
  - **Workarounds for users:** on the Lenovo tablet, unplug the stick and plug it in again.

## What to do

If you develop such an app:

- **Write everything out** before you give the drive back.
- **Tell the user what to do if the eject hangs:** unplug the stick and plug it in again. A drive that Android
  has mounted again can still hang at the next eject.
- **If your app dies while it holds the drive,** the drive is left without a driver and Android doesn't see it.
  The ioctl `USBDEVFS_CONNECT` brings the driver back. It fails with `EBUSY` while another process still holds
  the interface.

If you use one:

- **Copy important files off the drive** before you let an app use it directly.
- **When you are done,** let the app write everything out before it gives the drive back. If Android's eject then
  hangs, unplug the stick and plug it in again.

## Details

**Lenovo TB336FU.** After the hand-back, Android mounted the stick again in about a second. The next eject ended
in one of these ways:

| Outcome of the eject | Seen |
|---|---|
| Hung for about 60 s, then the stick dropped off the bus | yes |
| Hung for about 4 minutes, then Android mounted it again | yes |
| Finished in under a second | once |

The two kinds of hang were seen four times together. Without an app in between, the eject took under a second.

**Honor YLE-W09.** The app had been killed while it held the drive. After `USBDEVFS_CONNECT` the driver was back,
but Android called the drive unmountable. A look at the stick showed that both copies of its file table were
damaged. Nobody had copied the stick before, so it isn't known when that happened or whether the hand-back had
anything to do with it. Later writes to that stick failed too, so it may have been faulty.

## Tested on

- ▤ Lenovo TB336FU, on 28 and 29 November 2026, with one SanDisk Ultra USB 3.0 stick.
- ▤ Honor YLE-W09, on 28 November 2026, with one stick and one trial.

**Also searched as:** `USBDEVFS_GETDRIVER` · ENODATA · usb-storage · fsck
