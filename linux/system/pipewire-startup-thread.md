---
devices: [TB710FU]
component: PipeWire embedded in an Android app
status: workaround-tested
---

# An embedded PipeWire server crashes when the next client connects

▤ Lenovo TB710FU · Android 16

- **Symptom:** an Android app that contains a PipeWire server crashes in `strlen` when a client connects,
  some time after it started.
- **Cause:** PipeWire keeps a pointer to the user name that the startup thread looked up. Android stores
  that name per thread, so it is gone once the thread exits.
- **Fix:** in the app's PipeWire: copy the name into storage that lasts as long as the server. No
  upstream fix is known.

## What to do

In `pw_get_user_name`, copy the characters of `pw_name` before returning. Copying only the `passwd`
structure keeps the same bad pointer.

Until you can patch PipeWire, start the server from a thread that lives as long as it does.

xp's patch reads the name once and keeps the copy for the life of the process. It allows for two
threads starting at once and names of any length.

## How to check

Connect a client after the startup thread has exited, then again with that thread kept alive. Only the
first crashes.

The stack goes through `core_hello`, `core_event_marshal_info` and `spa_pod_builder_add`. The fault is
in how long the name lives, not in the message builder at the crash site.

## Details

[PipeWire 1.6.2](https://github.com/PipeWire/pipewire/blob/1.6.2/src/pipewire/pipewire.c#L699-L707)
returns the pointer it gets from `getpwuid`.
[Android's C library](https://android.googlesource.com/platform/bionic/+/refs/tags/android-16.0.0_r1/libc/bionic/grp_pwd.cpp#553)
keeps that result in thread-local storage. The server stores the pointer as part of its core
information and reads it again for each new client.

With an earlier form of the patch, `pactl info` and `pw-cli info 0` still show the expected user.

## Tested on

- ▤ TB710FU, with the server embedded in xp and an earlier form of the patch, which copied the name into a fixed buffer.
  The present form was tested on a Linux computer only.

**Patches from xp:** [user-name-copy](<../../patches/pipewire/user-name-copy.patch>)

**Also searched as:** SIGSEGV
