---
devices: [TB710FU]
component: FEX's Multiblock setting
status: workaround-tested
---

# x86 Chrome takes half a minute to start under FEX

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** x86 Chrome needs almost 30 seconds to start under the FEX emulator.
- **Cause:** FEX's Multiblock option translates larger pieces of code at a time. That makes code that runs often
  faster, but Chrome runs a great deal of code once while it starts.
- **Fix:** set `"Multiblock": "0"` in FEX's `Config.json`. The start took 3.4 seconds instead of 28.6. JavaScript that
  has warmed up then runs 20–30% slower.

## What to do

Try it for one start:

```sh
FEX_MULTIBLOCK=0 FEX /opt/google/chrome/chrome
```

To keep it, add this to FEX's configuration, system-wide in `/usr/share/fex-emu/Config.json`:

```json
{ "Config": { "Multiblock": "0" } }
```

Leave the option on for programs that start once and then compute for a long time.

**Leave `TSOEnabled` at 1.** It reproduces the memory order that x86 programs with several threads rely on. Turning it
off started Chrome no faster (3.3 seconds), and it can break such programs at random. The two settings
`VectorTSOEnabled` and `MemcpySetTSOEnabled` are off by default. Turning both on made V8's numeric code 3 to 4 times
slower on this processor, which lacks the LRCPC3 instructions.

## Details

Headless Chrome 155, one series. The rows after the first are a JavaScript suite in milliseconds, after warming up.

| | ARM64 Chrome | x86, Multiblock off | x86, Multiblock on |
|---|---|---|---|
| Start | 0.8 s | 3.4 s | 28.6 s |
| Method calls | 67 | 259 | 205 |
| Numeric code | 336 | 1217 | 1321 |
| Regular expressions | 49 | 182 | 128 |
| Sorting | 238 | 644 | 464 |
| New functions, run once | 92 | 536 | 534 |

Even warm, x86 JavaScript is several times slower than ARM64 Chrome. V8 first compiles the page's code to x86, and FEX
then translates that again. If the app also exists as a website, open it in an ARM64 browser.

## Tested on

- FEX-2610 with xp's changes, 15 October 2026. The effect of the setting on Discord and other Electron apps wasn't
  measured.
- Multiblock was FEX-2610's default. Later defaults were not checked.

**Also searched as:** slow startup
