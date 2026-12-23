# Linux programs on Android: notes

This repository is a knowledge base of the problems met while running unmodified desktop Linux programs in Android's
userspace, inside an ordinary Android app. That app is called *xp* throughout.

It records faults in Android itself, in makers' versions of it (One UI, ZUI, MagicOS, ColorOS), in graphics drivers (Adreno, Mali,
Xclipse), and in Linux programs and libraries (Chrome, Blender, Mesa). Many of them also affect ordinary Android apps, or
Linux on any computer. Each page covers one fault: what you see, why it happens, and the fix or workaround if one is known.

## Who this is for

- **Developers and AI agents** who run or emulate other systems' software on Android, especially with GPU acceleration. Agents:
  start with [AGENTS.md](AGENTS.md).
- **Android app developers** whose app uses several windows, external monitors, screen capture, video or USB drives.
- **Maintainers of the projects below.** Each page lists the faults found in that project, and what xp's patches for it change.
- **People with one of the [tested devices](devices/README.md)** who are looking for a cause or a workaround.

| | |
|---|---|
| **With patches from xp** | [Mesa](projects/mesa.md) (Zink, Turnip, llvmpipe, EGL) · [Linux](projects/linux-kernel.md) · [LKL](projects/lkl.md) (Linux Kernel Library) · [FEX](projects/fex.md) (x86 programs on ARM64) · [PipeWire](projects/pipewire.md) |
| **Known faults, no patches** | [LLVM](projects/llvm.md) · [systemd and util-linux](projects/systemd.md) · [Wine and DXVK](projects/wine-and-dxvk.md) · [GTK, GLib and Qt](projects/gtk.md) · [Xwayland and window managers](projects/xwayland.md) · [Android's developer tools](projects/android-tools.md) |
| **Applications** | [Chromium and Electron](projects/chromium.md) · [Firefox](projects/firefox.md) · [Blender](projects/blender.md) · [LibreOffice, Parsec and Minecraft](projects/other-applications.md) |

## Gallery

Browse through (reconstructed) visualizations of encountered issues:

- **[Graphics gallery](graphics-gallery.md):** web browsers, videos, 3D scenes and cameras
- **[Windows and input gallery](ui-gallery.md):** windows, monitors, screen sharing, keyboards and mice

| | |
|---|---|
| ![Two browser windows. The left one is completely black. The right one shows its toolbar and an animated aquarium.](graphics/mali/assets/mali-black-browser.svg)<br>[Chrome opens as a black window](graphics/mali/chrome-firefox-black-windows-dynamic-state.md) | ![Two browser windows playing colour bars. On the left every bar is a shade of green or magenta. On the right the bars have their own colours.](graphics/xclipse/assets/xclipse-chrome-video.svg)<br>[Green and magenta stripes in a video](graphics/xclipse/video-green-magenta-stripes.md) |
| ![Two channel lists. On the left the hash icons are solid squares, one with its top right corner cut out for a lock, and the speaker icon is right. On the right every icon has its shape.](graphics/mesa/assets/discord-stencil-squares.svg)<br>[Discord's icons turn into solid squares](graphics/mesa/discord-icons-solid-squares.md) | ![Two Blender windows with the same cube. On the left the floor is empty. On the right it has a grid with a red and a green axis.](graphics/adreno/assets/blender-grid.svg)<br>[Blender's floor grid is missing](graphics/adreno/blender-grid-missing-adreno-750.md) |

## Folders

Each folder's index lists its faults by symptom, with the fix.

| Folder | What is in it |
|---|---|
| [android/](android/README.md) | Programs killed or refused inside an app, screen sharing, video, sound, windows, keyboards, USB files, adb |
| [graphics/](graphics/README.md) | Drivers for Adreno, Mali and Xclipse GPUs, Mesa and LLVM, hardware video codecs |
| [hardware/](hardware/README.md) | Speed, heat and battery, refresh rates, monitors |
| [linux/](linux/README.md) | Chrome, Electron, X11 and Wayland, file systems, PipeWire, systemd, FEX and Wine |
| [devices/](devices/README.md) | A page per tested model, and the quirks of each maker's system |
| [projects/](projects/README.md) | For maintainers: the faults and patches of each project |

[Every page on one list](catalog/pages.md), or [sorted by topic](catalog/by-topic.md).

## Devices

| Device | Chip, GPU | Android |
|---|---|---|
| 📱 [Honor Magic8 Pro Air (LDY-AN00)](devices/honor/honor-ldy-an00.md) | Dimensity 9500 (MT6993), Mali-G1-Ultra MC12 | 16, 17 (MagicOS 11) |
| ▤ [Honor MagicPad 4 (YLE-W09)](devices/honor/honor-yle-w09.md) | Snapdragon 8 Gen 5, Adreno 829 | 16 (MagicOS 10), 17 (MagicOS 11) |
| ▤ [Lenovo Idea Tab (TB336FU)](devices/lenovo/lenovo-tb336fu.md) | Dimensity 6300 (MT6835), Mali-G57 MC2 | 15 (ZUI 17) |
| ▤ [Lenovo Legion Y900 13 (TB522FU)](devices/lenovo/lenovo-tb522fu.md) | Snapdragon 8 Elite, Adreno 830 | 16 (ZUXOS 2.0), 17 (ZUXOS 2.5) |
| ▤ [Lenovo Xiaoxin Pad Pro GT 11.1 (TB710FU)](devices/lenovo/lenovo-tb710fu.md) | Snapdragon 8 Gen 3, Adreno 750 | 16 (ZUXOS 1.5) |
| 📱 [OPPO Reno8 Lite 5G (CPH2343)](devices/oppo/oppo-cph2343.md) | Snapdragon 695, Adreno 619 | 13 (ColorOS 13) |
| 📱 [OPPO Reno13 (PKM110)](devices/oppo/oppo-pkm110.md) | Dimensity 8350, Mali-G615 MC6 | 16 (ColorOS 16) |
| 📱 [Samsung Galaxy S25 FE (SM-S731B)](devices/samsung/samsung-sm-s731b.md) | Exynos 2400, Xclipse 940 | 17 (One UI 9) |
| ▤ [Samsung Galaxy Tab S9 FE+ (SM-X610)](devices/samsung/samsung-sm-x610.md) | Exynos 1380, Mali-G68 MC5 | 16 (One UI 8.5) |

Each page lists that model's known problems. Other devices with the same chip, graphics driver or maker's system may behave the
same way. [Driver versions](devices/README.md) are in the devices folder.

## Patches

The [project pages](projects/README.md) explain xp's patches, and [patches/](patches/README.md) holds the ones released so far, for Mesa,
PipeWire, the Linux kernel and LKL. FEX's won't be published, because FEX accepts no AI-generated code.

## How findings are checked

Most findings come from work on xp. **Tested on**, on each page, names the devices
and versions, and says what wasn't tested. The `status` at the top says how far a finding got:

| Status | Meaning |
|---|---|
| `observed` | Seen; a fix on the page may be untested |
| `reproduced` | Made to happen again |
| `timing-tested` | Measured by timing |
| `workaround-tested` | A workaround or fix was tested; the page says where |
| `fixed-upstream` | Fixed by the project or vendor at fault |

Pictures are drawings, not screenshots. On its page, the line under each one says what is measured or invented.

<details>
<summary>Search the guide from a script</summary>

[`catalog/v1.json`](catalog/v1.json) lists every finding with its devices, keywords and status. In a local copy, with Python and
PyYAML, this finds the pages that contain every word:

```sh
python3 catalog/catalog.py --search "blender adreno"
```
</details>

## Licence

- **Text and pictures:** [CC BY 4.0](LICENSE). Share and adapt them, with credit to "Android User Linux Notes".
- **Scripts and code examples:** [MIT](LICENSE-MIT).
- **Patches** follow the licence of the files they change, given beside each one in [patches/](patches/README.md).
- **Code or text quoted from other projects** keeps its own licence.

Everything here comes without warranty: a workaround can fail or lose data on your device.

This guide is independent. It isn't affiliated with or endorsed by any company or project it names.
