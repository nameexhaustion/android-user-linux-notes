---
devices: [PKM110, YLE-W09]
component: Android's SELinux policy (execmod) and Wine's image loader
status: workaround-tested
---

# Wine fails at start with "noexec filesystem?" inside an Android app: mprotect returns EACCES

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** `wineboot` stops at once with `map_image_into_view failed to set 60000020 protection on
  … ntdll.dll" section .text, noexec filesystem?`. The filesystem isn't mounted `noexec`.
- **Cause:** Wine maps a DLL from its file, writes relocations into it and then makes it executable. Android
  doesn't let an app make a private file mapping executable once it has been written, which SELinux calls
  `execmod`.
- **Fix:** in Wine, or in the app that hosts it: hold the DLL's code in anonymous memory instead of a file
  mapping.

## What to do

Either of these made Wine start:

- **In Wine,** let `map_image_into_view` take its existing fallback, which reads the image into anonymous
  memory. Do this for program images only. Wine shares other files between processes through mappings, and
  a private copy of those keeps the desktop from being created.
- **In the app that runs Wine,** catch the `EACCES` from `mprotect(…, PROT_EXEC)` on a private file
  mapping. Copy the range into anonymous memory, move the copy over it with `mremap`, and repeat the call.

Both cost memory: the pages of a DLL are no longer shared between processes.

This affects native arm64 DLLs: Wine's own, and those built as ARM64EC or ARM64X. When the whole of Wine
runs under the FEX emulator, the DLL's own pages never need to be executable, and the fault doesn't occur.

## How to check

`strace` shows the pair of calls:

```text
mmap(0x7effe30000, 1048576, PROT_READ|PROT_WRITE, MAP_PRIVATE|MAP_FIXED, 5, 0x10000) = 0x7effe30000
mprotect(0x7effe30000, 1048576, PROT_READ|PROT_EXEC) = -1 EACCES (Permission denied)
```

A small C program tells it from a real `noexec` mount. Map a file `MAP_PRIVATE`, and make it executable
once untouched and once after you have written one byte:

| Memory | Made executable |
|---|---|
| Private file mapping, untouched | allowed |
| Private file mapping, one byte written | `EACCES` |
| Anonymous memory, written | allowed |

## Tested on

- Wine 11.21 on both devices, in November 2026, run by xp.
- Both changes were tested on the PKM110. With the one in Wine, a new prefix was ready in 10 s. With the one
  in the host app and an unmodified Wine, it took 12 s.
- That `execmod` is the rule at work follows from the table above, which was measured on the YLE-W09. Android
  logged no SELinux denial.

**Also searched as:** mprotect EACCES
