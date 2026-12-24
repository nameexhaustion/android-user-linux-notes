---
devices: [TB522FU, YLE-W09]
component: Android libcore, IoBridge and FileInputStream on sockets
status: observed
---

# Socket read timeout returns 0 bytes instead of an exception on Android

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5) · Snapdragon 8 Elite<br>▤ Honor YLE-W09 · Android 17 (MagicOS 11) · Snapdragon 8 Gen 5

- **Symptom:** an app waits for minutes although its socket has a timeout of a few seconds, or it reads zero
  bytes (`\0`) that the other side never sent.
- **Cause:** this happens when you read a socket through a `FileInputStream`, for example from a
  `ParcelFileDescriptor`, with a timeout set by `Os.setsockoptTimeval(…, SO_RCVTIMEO, …)`. On timeout,
  Android's `read()` returns 0 instead of throwing. The `read()` for a single byte then returns the 0 left
  in its buffer as if it were data.
- **Fix:** in the app: read into an array, and treat a result of 0 as a timeout. The fix passed tests on a
  computer but wasn't tested on a device.

## What to do

```java
int n = in.read(buf, 0, buf.length);          // buf is not empty
if (n == 0) throw new SocketTimeoutException();
if (n < 0) throw new EOFException();
```

- **Never call the `read()` without arguments** on such a stream. You can't tell its timeout from a real zero
  byte.
- **Check library code that wraps the stream.** A loop such as "read until I have 4 bytes" spins or waits
  again after each 0.
- **Or skip the stream:** `Os.read()` throws an `ErrnoException` with `EAGAIN` on timeout.

## How to check

Connect to a server that accepts and stays silent, set a timeout of 2 seconds and call `read()` once. With
this fault it returns 0 after 2 seconds.

## Details

When the time runs out, the kernel answers `EAGAIN`. Android's `IoBridge.read()` turns that into 0, which
suits non-blocking files. `java.net.Socket` with `setSoTimeout()` uses other code and wasn't checked.

## Tested on

- 13 December 2026, between the two tablets: a start with a 15-second timeout hung for almost four minutes.
  The log shows 15 zero bytes, one for each timeout.

## References

- [FileInputStream.read in Android's libcore](https://android.googlesource.com/platform/libcore/+/0fb6f4a6a15791c27ce794f44d09f6e92232f7f9/ojluni/src/main/java/java/io/FileInputStream.java#252)
- [IoBridge.read in Android 15](https://android.googlesource.com/platform/prebuilts/fullsdk/sources/+/refs/heads/androidx-constraintlayout-release/android-35/libcore/io/IoBridge.java#603)

**Also searched as:** read returns 0
