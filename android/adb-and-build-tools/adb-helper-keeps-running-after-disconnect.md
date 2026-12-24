---
devices: [YLE-W09, TB336FU, PKM110]
component: adb exec streams and app_process
status: workaround-tested
---

# Make a helper started over adb notice a lost connection and clean up

▤ Honor YLE-W09 · Android 16 (MagicOS 10)<br>▤ Lenovo TB336FU · Android 15 (ZUI 17)<br>📱 OPPO PKM110 · Android 16 (ColorOS 16)

- **Symptom:** a helper started with `adb shell` changes a setting, creates a display or records the screen. If
  the cable or Wi-Fi drops, it either dies before it can undo that, or keeps running unnoticed.
- **Cause:** the shell's `SIGHUP` can end it too early. If you protect it from that, nothing tells it that the
  connection is gone.
- **Fix:** in the tool that starts it: use an `exec:` stream, give the helper that stream as its input, and
  let it clean up when reading fails.

## What to do

Start it with `adb exec-out`, or the `exec:` service if you speak the protocol yourself:

```sh
trap '' HUP
exec 3<&0
CLASSPATH="$APK" setsid app_process / --nice-name=my-helper com.example.Helper <&3 3<&- &
wait
```

- **`exec 3<&0` and `<&3` matter.** Without them, the shell gives a background program `/dev/null` as input.
- **Treat an error like the end of the input.** When the connection drops, the read can fail with `EIO`
  instead of returning end of file. Clean up and exit in both cases.
- **Send a ping** every few seconds, and let the helper exit after 90 seconds without one. A Wi-Fi connection
  can die without either side being told.
- **Send a fixed first line** when the helper is ready. Skip other lines before it, because `app_process` may
  print warnings.
- **At start, look for an old copy** by its `--nice-name` and stop it.

## How to check

Start the helper, kill the adb client on the computer and run `adb shell ps -A | grep my-helper` after a few
seconds.

## Details

This doesn't survive the end of adb's own service on the device. Turning off Wireless debugging
[kills everything started over adb](../app-sandbox/programs-started-over-adb-die-with-wireless-debugging.md).
Keep what must be undone in a file, so that the next start can do it.

## Tested on

- ▤ Honor YLE-W09, October 2026: the helper ended 2 seconds after the client was killed, and 90 seconds after
  the last ping.
- ▤ Lenovo TB336FU and 📱 OPPO PKM110, 28 October 2026: the same way of starting works.

**Also searched as:** shell helper
