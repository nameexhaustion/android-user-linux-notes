---
component: "android.net.LocalSocket, LocalServerSocket(FileDescriptor)"
status: observed
---

# An app's local socket server stops accepting connections at some later time

Android · apps with a Unix socket server in Java or Kotlin

- **Symptom:** a Unix socket server in an Android app works at first. Minutes or hours later, new clients can't
  connect, although nothing closed it.
- **Cause:** Android's garbage collector closed the socket. The server was made from the file descriptor of a
  `LocalSocket` that the code no longer kept, and a `LocalSocket` closes its descriptor when it is collected.
- **Fix:** in the app: keep a reference to the `LocalSocket` for as long as the server runs.

## What to do

This pattern is needed for a socket at a path in the file system, because `LocalServerSocket(String)` only takes
abstract names:

```java
LocalSocket socket = new LocalSocket();
socket.bind(new LocalSocketAddress(path, LocalSocketAddress.Namespace.FILESYSTEM));
LocalServerSocket server = new LocalServerSocket(socket.getFileDescriptor());
```

`server` holds only the descriptor. Store `socket` in a field beside it, not in a local variable, and close both when
you stop the server.

The same care is needed wherever you take a raw descriptor out of an object that owns it.

## How to check

Call `Runtime.getRuntime().gc()` a few times after the server has started, then connect to it.

## Tested on

- Found in xp on 4 October 2026. The device and a test after the change weren't recorded.

**Also searched as:** garbage collection · EBADF · finalize
