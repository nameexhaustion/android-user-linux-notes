---
devices: [PKM110, CPH2343]
component: "Mesa's rusticl (OpenCL) on Zink"
status: workaround-tested
---

# clinfo finds no OpenCL device with Mesa's rusticl on a phone's GPU

📱 OPPO PKM110 · Android 16 · Dimensity 8350 · Mali-G615, Arm driver r44p1<br>
📱 OPPO CPH2343 · Android 13 · Snapdragon 695 · Adreno 619, Mesa Turnip

- **Symptom:** `mesa-opencl-icd` is installed and OpenGL works through Zink, but `clinfo` shows no device.
- **Cause:** rusticl, Mesa's OpenCL, turns no driver on by default. Its developers do this on purpose until open issues
  are solved.
- **Fix:** in the container or host app: set `RUSTICL_ENABLE=zink` for every program.
  - **Workarounds for users:** start the program with `RUSTICL_ENABLE=zink`.

## What to do

```sh
sudo apt install mesa-opencl-icd clinfo
RUSTICL_ENABLE=zink clinfo
```

Zink itself has to work first. On an old Qualcomm driver it
[doesn't start](zink-software-rendering-no-timeline-semaphore-adreno-619.md), so use Turnip there.

Mesa's own list of drivers for this variable doesn't name Zink, so expect faults.

## What to expect

| | Geekbench 7, OpenCL |
|---|---|
| PKM110, rusticl on Zink | 4191, all 11 workloads |
| PKM110, Arm's own OpenCL driver | 8207, all 11 workloads |
| CPH2343, rusticl on Turnip | 7 of 11 workloads, then "device lost" in Feature Matching, and a hang |
| CPH2343, Qualcomm's own OpenCL driver | 982, all 11 workloads |

- **The "device lost" has no known cause.** It was seen in one benchmark on the Adreno 619 and wasn't looked into.
- There are no 64-bit floats and no shared virtual memory. Images and 16-bit floats work.
- Each GPU was listed twice. Why wasn't checked.
- The maker's driver was the better choice on both phones.
  [Loading it](../../android/app-sandbox/opencl-library-not-accessible-for-namespace.md) takes more work.

## Tested on

- Both phones on 4 October 2026 for rusticl, and on 4 November 2026 for the makers' drivers. One Geekbench run each is
  recorded.

## References

- Mesa: [Rusticl](https://docs.mesa3d.org/rusticl.html), on why no device is on by default, and
  [`RUSTICL_ENABLE`](https://docs.mesa3d.org/envvars.html#envvar-RUSTICL_ENABLE)

**Also searched as:** OpenCL Android · Number of devices 0
