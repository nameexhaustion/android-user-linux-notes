---
devices: [CPH2343]
component: Android FileObserver and inotify
status: workaround-tested
---

# FileObserver gets no events and reports no error

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** `FileObserver.startWatching()` returns normally, but events never arrive. Or they stop as soon
  as another part of the app watches the same folder.
- **Cause:** one of these:
  - The app reached a limit for `inotify`. `FileObserver` makes a single `inotify` instance per process, on
    first use. If that fails, it never tries again, and it tells you nothing.
  - Two observers watch one folder. They share one kernel watch: only the later one gets events, and stopping
    either one stops both.
  - The folder was deleted or renamed and created again. The watch belongs to the old folder.
- **Fix:** in the app: use one observer per folder, create the first one early, and check that the watch exists.

## What to do

1. **Create an observer at app start,** before anything else in the process can use up the instances.
2. **Keep one observer per folder** and pass its events on to every part that needs them. Watch for all the
   event types they need together.
3. **Check the watch.** Find the descriptor in `/proc/self/fd` that points to `anon_inode:inotify`. Its
   `/proc/self/fdinfo/<fd>` must have a line with the folder's inode number, in hexadecimal.
4. **Start again after the folder is replaced.** `DELETE_SELF`, `MOVE_SELF` and `IN_IGNORED` (0x8000) tell you.
5. **If the watch is missing, retry a few times** with growing pauses, such as 5 s, 30 s and 2 minutes. Then
   fall back to reading the folder.

## How to check

```sh
adb shell cat /proc/sys/fs/inotify/max_user_instances /proc/sys/fs/inotify/max_user_watches
```

On the CPH2343 the limits are 128 instances and 75,960 watches. All processes of the app share them,
including Linux programs that it runs.

## Details

If a program still has a file in the folder open, `rm -rf` sends no `DELETE_SELF` until that file is closed. Moving
the folder away sends `MOVE_SELF` at once.

## Tested on

- 📱 OPPO CPH2343, 10 December 2026, with a small test program: shared watches, replaced folders and 128
  instances in use. The checks above found each case, and observers worked again after a folder was replaced.

## References

- [FileObserver](https://developer.android.com/reference/android/os/FileObserver)
- [inotify(7)](https://man7.org/linux/man-pages/man7/inotify.7.html)
