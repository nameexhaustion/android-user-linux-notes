[Field guide](../README.md)

# Projects

For maintainers of the projects that xp runs or patches. Each page says which faults were found, whose they are, and what is known
about a fix.

## With patches

These pages explain xp's patches: what goes wrong, where in the code, what the patch changes, and whether upstream has fixed it
since. Some patches undo what a project did on purpose, or change code it has replaced: they are marked *not for upstream*. A few fixes aren't listed yet. The files are in
[patches/](../patches/README.md), for Mesa, PipeWire, the Linux kernel and LKL so far.

Most were written with AI help. The note at the top of each page gives that project's rule on such code. FEX accepts none, so its
patches won't be published here: its page only describes the faults.

| Project | Covers | What is there |
|---|---|---|
| [Mesa](mesa.md) | Zink, the threaded context, Turnip, llvmpipe, softpipe, EGL and GBM | 46 patches [here](../patches/README.md#mesa) |
| [Linux](linux-kernel.md) | The kernel's own file system code: ntfs3, exFAT, UDF and FAT | 31 patches [here](../patches/README.md#linux-kernel-library), listed with LKL's |
| [LKL](lkl.md) | Linux as a library, which xp uses for USB drives and disk images | 39 patches [here](../patches/README.md#linux-kernel-library) |
| [FEX](fex.md) | x86 and x86-64 programs on ARM64 | Selected faults and fixes |
| [PipeWire](pipewire.md) | Sound, cameras and screen sharing | 16 patches [here](../patches/README.md#pipewire) |

## Libraries and system programs without patches

| Project | Faults listed |
|---|---:|
| [LLVM](llvm.md) | 2 |
| [systemd and util-linux](systemd.md) | 6 |
| [Wine and DXVK](wine-and-dxvk.md) | 3 |
| [GTK, GLib and Qt](gtk.md) | 10 |
| [Xwayland and window managers](xwayland.md) | 11 |
| [Android's developer tools](android-tools.md) | 14 |

## Applications without patches

Most faults met in an application lie below it, in a driver, in Mesa or in the program that hosts it. The pages say which.

| Project | Faults listed |
|---|---:|
| [Chromium and Electron](chromium.md) | 47 |
| [Firefox](firefox.md) | 13 |
| [Blender](blender.md) | 4 |
| [LibreOffice, Parsec and Minecraft](other-applications.md) | 6 |
