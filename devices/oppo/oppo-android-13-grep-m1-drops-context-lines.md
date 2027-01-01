---
devices: [CPH2343]
component: grep in the Android 13 shell
status: workaround-tested
---

# grep -m 1 -A prints only the match, without the lines after it, in an Android 13 shell

📱 OPPO CPH2343 · Android 13 (ColorOS 13)

- **Symptom:** a script run through `adb shell` loses the lines it wanted after a match. It searched with both
  `-m 1` and `-A`.
- **Cause:** this phone's `grep` stops at the first match and drops the lines that should follow it. Why is
  unknown.
- **Fix:** in scripts that run on the device, don't combine `-m 1` with `-A`. Cut the output with `head`, or use
  `awk`.

## What to do

For one match and the 32 lines after it:

```sh
grep -E -A 32 PATTERN | head -n 33
```

With a single match in a long input, `grep` can go on reading to the end after `head` has exited, because it has
nothing more to write. That can matter on a long `dexdump`. One `awk` program that exits after the last wanted line
stops early:

```sh
awk '/PATTERN/ { n = 33 } n { print; if (--n == 0) exit }'
```

This `awk` line is an example that wasn't run on the phone.

## How to check

```sh
adb shell "printf 'match\nafter\n' | grep -E -m 1 -A 32 match"
```

On the affected phone this prints only `match`. GNU `grep` prints both lines.

## Tested on

- 📱 OPPO CPH2343, 29 December 2026. The `grep` version wasn't recorded.
- The same script's `grep -m1 -A 27` pipeline worked on a Lenovo TB336FU, a Lenovo TB522FU and a Samsung
  SM-S731B. Other Android 13 builds weren't checked.
- The `head` form returned the wanted lines on the CPH2343. An `awk` parser for that script's own output returned
  the right value on all four devices.

**Also searched as:** context lines · after context · adb shell script
