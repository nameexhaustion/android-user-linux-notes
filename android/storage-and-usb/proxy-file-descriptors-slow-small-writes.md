---
devices: [YLE-W09, TB336FU]
component: Android's proxy file descriptors (AppFuse)
status: timing-tested
---

# Small writes through openProxyFileDescriptor are about 40 times slower than to the file itself

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829<br>
▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** a program that writes in small pieces is slow on a file that an Android app opened with
  `StorageManager.openProxyFileDescriptor`.
- **Cause:** every write goes from the kernel to the app that serves the file, and back.
- **Fix:** in the app: pass on the provider's own descriptor if you don't need the proxy. In the program that
  writes: write in pieces of 128 KiB.

## What to do

- **Collect small writes** in a buffer of 128 KiB. Larger pieces gain nothing more, because the kernel splits
  them at that size.
- **Serve the file from one process.** Handing each request on to a second process doubled the time or more.

## Details

A 16 MiB file in the app's own storage, already in memory, on the YLE-W09. Each value is the median of three
runs:

| Piece size | Direction | The file itself | Proxy | Proxy, with a second process behind it |
|---|---|---:|---:|---:|
| 4 KiB | read | 4.0 ms | 22.5 ms | 28.5 ms |
| 4 KiB | write | 5.3 ms | 203.0 ms | 488.4 ms |
| 128 KiB | read | 2.4 ms | 20.3 ms | 39.4 ms |
| 128 KiB | write | 3.4 ms | 20.2 ms | 40.9 ms |

The last column comes from a separate series.

On an exFAT microSD card in the TB336FU, the proxy with a second process reached 26 MiB/s in pieces of 128 KiB,
in both directions. Random reads of 4 KiB reached 1.6 MiB/s. The same reads on the file itself came from
memory, so they say nothing about the card's speed.

A single write of 64 bytes took about 1.2 ms on the TB336FU.

## Tested on

- ▤ Honor YLE-W09 and ▤ Lenovo TB336FU, in November and December 2026, with small test programs. The times
  leave out the final `fsync`.

## References

- [`StorageManager.openProxyFileDescriptor`](https://developer.android.com/reference/android/os/storage/StorageManager)
  in Android's reference.

**Also searched as:** slow writes · ProxyFileDescriptorCallback
