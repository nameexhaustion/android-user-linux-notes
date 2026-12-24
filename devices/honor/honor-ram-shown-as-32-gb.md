---
devices: [LDY-AN00]
component: "ActivityManager.MemoryInfo.advertisedMem, probably with Honor's HyperHold"
status: observed
---

# An app shows 32 GB of memory on a 16 GB Honor phone

📱 Honor LDY-AN00 · MagicOS 11 · MediaTek MT6993

- **Symptom:** a system information app reports twice the memory that the phone was sold with.
- **Cause:** the app shows `ActivityManager.MemoryInfo.advertisedMem`. On this phone it is 32 GB, twice the real
  memory. It probably includes 16 GB of storage that Honor's HyperHold uses as extra memory ("RAM extension").
- **Fix:** in the app: take `totalMem` and round it up to the next size that phones are sold with. Built, not tested
  on the phone.

## What to do

| Value | On this phone | What it is |
|---|---|---|
| `MemoryInfo.advertisedMem` | 32 GB | Twice the real memory; probably includes the RAM extension |
| `MemoryInfo.totalMem`, or `MemTotal` in `/proc/meminfo` | 15.0 GiB | Real memory without what the kernel and hardware reserve |
| `ro.boot.ddr_size` | 16 GiB | The memory chips; a system property of this phone |

- To show the size, round `totalMem` up: 15.0 GiB becomes 16.
- To decide how much memory your app may use, take `totalMem` or `availMem` as they are, never `advertisedMem`. The
  extension is storage and much slower.

## How to check

```sh
adb shell grep -E 'MemTotal|SwapTotal' /proc/meminfo
adb shell getprop ro.boot.ddr_size
```

## Tested on

- One phone, on 23 October 2026. With the extension turned off, the value wasn't read, so the cause isn't
  confirmed.
