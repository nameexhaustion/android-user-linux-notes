---
devices: [YLE-W09]
component: a sandbox around Qualcomm's Vulkan driver
status: workaround-tested
---

# Flatpak Firefox opens a black window on Qualcomm's driver while other Flatpak apps work

▤ Honor YLE-W09 · Snapdragon 8 Gen 5 · Adreno 829, Qualcomm driver 512.842

- **Symptom:** Firefox from Flathub shows only black. Other Flatpak apps draw, and so does Firefox installed
  without Flatpak.
- **Cause:** with Qualcomm's driver, window buffers arrive as Android buffer handles over a socket. The sandbox
  around the driver refused the call that reads them, `recvmsg`.
- **Fix:** in the sandbox: allow `recvmsg` on sockets for the driver.
  - **Workarounds for users:** use Turnip, Mesa's driver for Adreno.

![The same browser window twice. With one graphics driver it is solid black. With the other it shows its toolbar and a page.](assets/flatpak-firefox-black.svg)

*Illustration with an invented page.*

## What to do

This matters if you filter system calls around an Android GPU driver, as xp does. xp now lets the driver call
`recvmsg` when the descriptor is a socket. `recvfrom` and `recvmmsg` stay refused.

## How to check

- Run the same Firefox outside Flatpak. If that is black too, this isn't the fault; on Mali see
  [black browser windows](../mali/chrome-firefox-black-windows-dynamic-state.md).
- Look in your sandbox's log for a refused `recvmsg`, or for an
  [`AHardwareBuffer_recvHandleFromUnixSocket`](https://developer.android.com/ndk/reference/group/a-hardware-buffer#ahardwarebuffer_recvhandlefromunixsocket)
  that fails.

## Details

Only Firefox failed because it sets `SO_PASSCRED` on its sockets, which asks for the sender's identity. xp then
checks every `recvmsg` of that program, including the driver's. GNOME Calculator doesn't set it, so its buffers
arrived unchecked. Other apps that set `SO_PASSCRED` should fail the same way, but none was tried.

## Tested on

- Firefox 160.0.1 from Flathub on runtime 25.08. After the change it drew `about:support` with the Adreno 829 and
  Wayland.

**Also searched as:** seccomp · dma-buf · AHB
