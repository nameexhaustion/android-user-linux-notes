---
devices: [YLE-W09]
component: "adb server on localhost:5037"
status: workaround-tested
---

# Other apps can use the adb server you run on your phone or tablet

▤ Honor YLE-W09 · Android 16 (MagicOS 10)

- **Symptom:** nothing visible. You run `adb` on the device itself, in Termux or another Linux environment, and
  connect it to the same device. From then on, other apps on the device can use that connection too.
- **Cause:** the adb server listens on `localhost:5037`, which all apps on a device share. It doesn't ask who is
  connecting. Pairing only protects the step from the server to the device.
- **Fix:** in the app or environment that runs adb: put the server on a socket file in private storage.
  - **Workarounds for users:** set `ADB_SERVER_SOCKET` as below, or run `adb kill-server` whenever you are done.

## What is exposed

As long as the server runs and has a device connected, an app with network access gets what `adb shell` gets on
that device. That is far more than an app may normally do. It applies to every device the server is connected to.

An adb server on your computer, with the phone on a cable, isn't reachable by the phone's apps in this way.

## What to do

**Use a private socket.** Set this before the first `adb` command, for example in `~/.profile`:

```sh
adb kill-server                     # stops a server that already listens on 5037
export ADB_SERVER_SOCKET=localfilesystem:$HOME/.adb-server.sock
adb devices                         # starts the server on the socket file
```

- The file must be in the app's private data, as Termux's home folder is. Don't put it in shared storage.
- **Every program that uses adb needs the variable.** An `adb` started without it, for example through `sudo` or
  `env -i`, starts a second server on port 5037. A small wrapper script named `adb`, first in `PATH`, can set it.
- Programs that connect to port 5037 themselves, without the `adb` command, no longer find the server.

**Or stop the server after use** with `adb kill-server`. The device stays paired. The server is open to other apps
until then, and the next `adb` command starts it again.

Turn off Wireless debugging when you don't need it.

## How to check

With your server running, look for the default port:

```sh
nc -z 127.0.0.1 5037 && echo "open to every app" || echo "nothing on 5037"
```

## Tested on

- ▤ YLE-W09, October 2026: an app could use the server that another app had started.
- With Ubuntu's adb 34.0.5 on a socket file, `adb connect` and `adb shell` worked and nothing listened on 5037.
  This was in xp. Termux itself wasn't tried.

**Also searched as:** Termux adb · adb start-server
