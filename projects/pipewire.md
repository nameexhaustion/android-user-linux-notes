[Field guide](../README.md) / [Projects](README.md)

# PipeWire: patches and faults

> **PipeWire accepts AI-generated commits, with conditions.** Its
> [AGENTS.md](https://gitlab.freedesktop.org/pipewire/pipewire/-/blob/master/AGENTS.md) says that a human who understands the change
> must open the merge request and take responsibility for it. AI-written replies to reviewers aren't allowed, nor are AI-written
> issue descriptions and comments. Most of these patches were written with AI help.

xp runs the PipeWire server, with its PulseAudio module, inside an Android app. Linux programs connect to it as usual.
The patches are made for PipeWire 1.6.12 (`d3069f761`).

[16 patches are in patches/](../patches/README.md#pipewire): 10 of general use, 2 for faults already fixed on master, and 4 only for
xp. They are smaller than the rows below, so some rows cover two or three of them. A few more fixes aren't listed yet.

- **"Not upstream"** means that master at `fe5ee773e159` still had the same code on 2026-12-22. It was only read, not
  run, and issues and merge requests weren't searched.

Not faults of PipeWire, but easily met: [every program hangs at a small server](../linux/system/pipewire-clients-hang-no-access-module.md) and
[the picture runs ahead of the sound](../linux/system/pipewire-video-ahead-of-sound-sink-latency.md).

## Library

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| [The server crashes when the next client connects](../linux/system/pipewire-startup-thread.md) after the thread that started it has ended | `pw_get_user_name`, `src/pipewire/pipewire.c` | Keeps a copy of the user name. On Android, `getpwuid` returns memory that belongs to the calling thread | Not upstream |
| Doesn't build with Android's C library, which lacks `pthread_cancel`, `pthread_setaffinity_np` and gettext | `data-loop.c`, `thread.c`, `pipewire.c` | Stops the data loop by asking it to quit, sets the affinity by thread ID, and makes translation do nothing | In part: [aa4ae0614](https://gitlab.freedesktop.org/pipewire/pipewire/-/commit/aa4ae0614) (2026-11-18) builds without `pthread_setaffinity_np`, but returns `-ENOTSUP`. The rest isn't upstream |
| A node's count of missed cycles can be read only through the profiler | `impl-node.c`, `impl-node.h` | Adds a public function to read the count, and one to add to it | Not upstream |

xp's copy of the user name is a plain static buffer of 256 bytes without a lock. Upstream should rather call `getpwuid_r` once and
keep the result.

For the Android build, checks in Meson for each function would be better than xp's checks for Android. Someone should
also confirm that asking the data loop to quit can't hang where `pthread_cancel` would have ended it.

## PulseAudio module

All in `src/modules/module-protocol-pulse`.

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Each message to a client costs an extra wakeup: it is queued, and sent once the socket reports that it is writable | `client_queue_message`, `client.c` | Sends at once if nothing is queued, with header and body in one `sendmsg`. Waits only if the socket is full | Not upstream. Related: [79706534e](https://gitlab.freedesktop.org/pipewire/pipewire/-/commit/79706534e) merges requests for data (2026-10-22) |
| Each message read costs a `recv` for the header, one for the body, and a last one that finds nothing | `do_read`, `server.c`, `client.h` | Reads what is there into an 8 KiB buffer for each client and takes messages from it. Large bodies are still read directly | Not upstream |
| Nobody can see which delay a client asked for, because `pulse.min.req` replaces it | `pulse-server.c` | Publishes the original request as a stream property, in frames and rate | Not upstream. The name has to be agreed |
| A stream doesn't show its client's own format and channels, and `pw-top` counts no errors when a PulseAudio client is late | `pulse-server.c` | Publishes both as properties, and adds each underrun or overrun to the node's count | Not upstream. The count needs the function above, and a server that runs in the same process as the graph |
| A cached sample larger than the stream buffer plays wrongly | `pulse-server.c`, `server.c`, `sample-play.c` | Makes the upload buffer as large as the sample. See below | Fixed on master by [b7aae374][sample] (2026-04-30), not in 1.6.12 |
| Someone else who can write to the runtime folder can plant a link there. The server then empties the link's target and writes its process ID into it, or makes the target readable and writable by everyone | `create_pid_file`, `utils.c`; `start_unix_server`, `server.c` | Opens the PID file without following links, and changes the socket's mode through a descriptor that is checked to be a socket. See below | Not upstream on 2026-12-23 |

**Sending at once:** in a test with 3 clients for 4 s, `epoll_ctl` calls went from 1,586 to 340, sends from 1,429 to 779, and
all of the server's system calls from 13,210 to 10,815. Before it goes upstream, check that sending from
inside `client_queue_message` can't re-enter code that isn't ready for it.

**Late clients:** the guide page on [crackling](../linux/system/pipewire-audio-crackles-when-system-is-busy.md) shows what these
look like to a user, and a setting that helps.

### Links in the runtime folder

On an ordinary desktop only you can write to PipeWire's runtime folder, so this matters where that folder is shared: for example
when an app runs the server for programs it trusts less. What it allows depends on
what the link points to: a start-up file made writable for everyone could let someone run code as the server's user.

The native protocol's lock file follows a link too, but doesn't empty its target. Upstream fixed that part in [95ef466b9][lock] (2026-04-24), which isn't in
1.6.12, and the second patch here does the same.

xp's change is built only for Android, but nothing in it needs Android. Upstream should drop the `#ifdef`. The fault was found by
reading the code, not in use. On two Android devices, links planted at the PID file and at the lock file left their targets
unchanged. Swapping the socket for a link wasn't tried.

### Large cached samples

Stock 1.6.12 plays samples of up to 4 MiB correctly. Above that, the end of the sample wraps around and overwrites its
start: in a 5 MiB sample, the last 1 MiB was heard in place of the first.

Fixing the upload alone isn't enough: the playback also reads the sample as a ring of the stream buffer's size. xp's patch had missed
that until 23 December 2026, and now copies the sample directly, as upstream does.
Upstream's commit is the better one to take, and worth requesting for the 1.6 branch.

**How these patches were tested:** cleaned-up versions of nine of them, all but the large samples, the two for links and the embedding below, were built together
for Android and Linux. On Linux, PipeWire's tests for the client, library, loop, context and support passed once, and
playback, recording and the new properties worked in a short test. The cached samples were compared byte by byte on Linux, with
stock 1.6.12 and with xp's build. xp's Android app is built with all of them.

## Only for xp

- **A library name without a version.** Android unpacks only files named `lib*.so` from an app.
- **A 1 MiB stream buffer instead of 4 MiB.** Each stream ends up using all of its buffer. 1 MiB still holds 2.7 s of
  stereo float sound at 48 kHz.
- **Library and runtime folders passed through a function.** An app can't safely change environment variables while Java
  code may be reading them.

[lock]: https://gitlab.freedesktop.org/pipewire/pipewire/-/commit/95ef466b9bd7d46eeb4690eb89cfa87885f6855f
[sample]: https://gitlab.freedesktop.org/pipewire/pipewire/-/commit/b7aae374bf50e45ea3af39f19eb87f8ef03a9a5e
