---
component: Wayland compositors without xdg-foreign
status: workaround-tested
---

# An Electron app looks frozen because its file chooser opened as a separate window

Wayland · Electron and Chromium with a GTK or portal file chooser

- **Symptom:** you click "Upload" or "Open". The file chooser appears as a window of its own, or somewhere out
  of sight. The app's window doesn't react until the chooser is closed.
- **Cause:** the app and the chooser use different toolkits or run in different processes, so they connect their
  windows through the protocol xdg-foreign. Without it, the compositor can't know that the chooser is a dialog
  of the app.
- **Fix:** in the compositor: implement xdg-foreign, `zxdg_exporter` and `zxdg_importer`, in both versions 1 and
  2.
  - **Workarounds for users:** look for the chooser among the open windows, and close or use it. The app then reacts again.

![An app and its Open file window, twice. On the left they are two separate windows, and the app is greyed out and doesn't react. On the right the Open file window lies in front of the app, inside its window.](assets/file-chooser-own-window.svg)

*Illustration with an invented app. The chooser filled the whole screen where this was seen; it is drawn smaller here
so that both windows show. The right side was not checked on a device.*

## What to do

Chromium exports its window and gets a handle. GTK 3's file chooser, or the desktop portal, imports the handle
and calls `set_parent_of` on the dialog.

1. **Offer both versions.** GTK 3, and with it xdg-desktop-portal-gtk, uses version 1. Portals built on GTK 4
   use version 2.
2. **Treat `set_parent_of` like `xdg_toplevel.set_parent`,** also between two clients.
3. **Expect it early or late.** It can arrive before the dialog has its `xdg_toplevel`: remember it and apply it
   then. It can also arrive after the dialog is on screen: move the dialog to its parent.
4. **Undo it** when the imported or the exported object is destroyed, unless the client has set another parent
   since.
5. **Use random handles.** Anyone who knows a handle can attach a dialog to that window.
6. For a handle that isn't valid, send `destroyed` on the imported object at once.

## How to check

`wayland-info | grep foreign` should list `zxdg_exporter_v1`, `zxdg_importer_v1` and both `v2` globals.

## Tested on

- Claude Desktop, an Electron app, in xp's compositor on Android, where each window without a parent becomes an
  Android window. In December 2026 its file chooser opened inside the app's window. The device wasn't recorded.
- The order of events, the version 1 and version 2 paths and invalid handles were covered by tests with a test
  client only. A portal's file chooser wasn't tried.

**Also searched as:** `zxdg_exporter_v2` · `zxdg_importer_v2` · xdg-foreign-unstable · file picker · portal parent window · window frozen
