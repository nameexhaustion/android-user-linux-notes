---
devices: [PKM110, CPH2343]
component: libpci and Android's hidden PCI directories
status: workaround-tested
---

# Chrome's GPU process exits with exit_code=256 and Firefox loses WebGL in an Android app once libpci3 is installed

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** Chrome for Linux loses its GPU process three times and then draws in software. Firefox loses
  WebGL 2 and hardware rendering. It starts after you install a package that brings in `libpci3`.
- **Cause:** both browsers load `libpci` to look for graphics cards. Android hides the PCI directories from
  apps, and `libpci` answers that error by ending the whole process with `exit(1)`.
- **Fix:** in an app that hosts Linux programs: show an empty `/sys/bus/pci/devices` directory.
  - **Workarounds for users:** remove `libpci3` if nothing you need depends on it.

## What to do

- **In a host app,** an empty `/sys/bus/pci/devices` is enough: `libpci` finds no cards and returns
  normally.
- **As a user,** `sudo apt remove libpci3` on Debian or Ubuntu. Read the list of packages that would go with
  it before you agree.

Don't start Chrome with `--in-process-gpu` to get around it. The `exit(1)` then ends the browser.

## How to check

```sh
python3 - <<'EOF'
import ctypes
pci = ctypes.CDLL("libpci.so.3")
pci.pci_alloc.restype = ctypes.c_void_p
access = ctypes.c_void_p(pci.pci_alloc())
pci.pci_init(access)
pci.pci_scan_bus(access)
print("ok")
EOF
```

With this fault, Python ends without printing `ok`, after the message
`pcilib: Cannot open /proc/bus/pci/devices`.

## Tested on

- 📱 OPPO PKM110, on 6 October 2026, with Chrome and Firefox for Linux run by xp. The fault and the
  empty directory were both tested there.
- 📱 OPPO CPH2343: with `libpci3` installed and the empty directory in place, the GPU process didn't exit.
  The fault itself wasn't provoked there.

## References

- Firefox: [bug 1696691](https://bugzilla.mozilla.org/show_bug.cgi?id=1696691) is the same `libpci` exit on ARM Linux,
  fixed for Firefox 105.

**Also searched as:** WebGL2 · software rendering
