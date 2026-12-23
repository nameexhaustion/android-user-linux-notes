---
devices: [TB710FU]
component: Wayland compositors with xdg-output version 3, SDL
status: workaround-tested
---

# SDL2 programs don't start on Wayland: "The video driver did not add any displays"

▤ Lenovo TB710FU · Android 16 · seen with SDL 2.32 on xp's compositor

- **Symptom:** every program that uses SDL2 stops at the start with `The video driver did not add any displays`. Other
  Wayland programs work.
- **Cause:** the compositor offers xdg-output version 3 but doesn't send `wl_output.done` after its events. SDL waits
  for that second `done` and never adds the screen.
- **Fix:** in the compositor: send `wl_output.done` after the `zxdg_output_v1` events.
  - **Workarounds for users:** if the compositor runs Xwayland, start the program with `SDL_VIDEODRIVER=x11` (not
    tried).

## What to do

1. When a client calls `get_xdg_output`, send `logical_position`, `logical_size`, `name` and `description`. Then:
   - object version 1 or 2: send `zxdg_output_v1.done`
   - object version 3: send `done` on the `wl_output` that the client named, if that is version 2 or later
2. Do the same each time the logical size or position changes.

The protocol asks for this: from version 3 on, compositors "must send wl_output.done instead".

## How to check

Run the program with `WAYLAND_DEBUG=1`. After `zxdg_output_v1` … `logical_size` there must be another `wl_output` …
`done`. With this fault, only the first one arrives, before the xdg-output events.

## Details

SDL counts the `done` events: one for `wl_output`, and one more if the compositor offers xdg-output. Read in SDL's
source:

| Version | Waits for the second `done` |
|---|---|
| 2.0.14 to 2.0.20 | No, it doesn't use xdg-output |
| 2.0.22 to 2.32.10 | Yes |
| SDL 3, December 2026 | Yes |

## Tested on

- ▤ Lenovo TB710FU, 6 October 2026: with the change, a test program with SDL 2.32.10 opened its window and received
  input. Other SDL versions weren't run.

## References

- [xdg-output protocol](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/unstable/xdg-output/xdg-output-unstable-v1.xml)
- SDL: `display_handle_done` in
  [SDL_waylandvideo.c](https://github.com/libsdl-org/SDL/blob/release-2.32.10/src/video/wayland/SDL_waylandvideo.c)
