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

xp keeps one copy for the life of the process. A change meant for upstream should also handle two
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

With the copy in place, `pactl info` and `pw-cli info 0` still show the expected user.

## Tested on

- ▤ TB710FU, with the server embedded in xp.

**Also searched as:** SIGSEGV
