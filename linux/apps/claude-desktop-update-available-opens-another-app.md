---
devices: [YLE-W09]
component: Claude Desktop for Linux, Wayland compositors that manage X11 windows through Xwayland
status: observed
---

# "Update available" in Claude Desktop for Linux seems to do nothing, or opens ChatGPT

▤ Honor YLE-W09

- **Symptom:** clicking **Update available** shows no dialog and doesn't update. A link opens in another program,
  whose window can stay behind.
- **Cause:** on Linux, Claude Desktop updates through apt, and the button only opens a documentation link. No web
  browser was installed, and ChatGPT declares itself a handler for `https` links, so it got the link.
- **Fix:** in the compositor: [let the X11 program come forward](#details) when it holds the click's token, so that the
  user sees where the link went.
  - **Workarounds for users:** update Claude Desktop with apt, and install a web browser for links. Neither was tried.

## What to do

Run `sudo apt update`, then upgrade the Claude Desktop package. To send links to a browser, install one and set it as
the default:

```sh
xdg-settings set default-web-browser <browser>.desktop
```

## How to check

Claude Desktop's `main.log` has an `[openExternal]` line for each link it opens. Here ChatGPT processes started
within about a second of them, and the link did open in ChatGPT.

## Details

**Why ChatGPT's window stayed behind.** This part comes from reading source code and wasn't traced live. Claude
Desktop is a Wayland program and ChatGPT an X11 one. ChatGPT asked to come forward with `_NET_ACTIVE_WINDOW`, and
xp's compositor dropped the request. The Wayland token for such a handover (`xdg_activation_v1`) can't be used by
an X11 program.

**For compositor authors.** A trace on an ARM64 Linux computer showed that a second start of ChatGPT with
`XDG_ACTIVATION_TOKEN` set makes the running window set `_NET_STARTUP_ID` to that token, then send
`_NET_ACTIVE_WINDOW` several times at once. Accept the request if that property holds a token that is unused, recent
(xp allows 10 seconds) and made by the focused program from a real press, or by a launch from the compositor. xp
also ignores repeated requests with a token it has just used, so they can't take another launch's token. This passed
an automatic test with Xwayland. The real button wasn't retried on a device, and it isn't known yet whether Claude
Desktop's token reaches ChatGPT.

A program that drops the token, or an X11 program that opens the link, still leaves the target behind.

## Tested on

- The Honor MagicPad 4 (YLE-W09), 1 January 2027. The app versions weren't recorded.
- A TB522FU was reported to show the same symptom. Its default browser and ChatGPT weren't checked.

**Also searched as:** shell.openExternal · x-scheme-handler/https · link opens behind
