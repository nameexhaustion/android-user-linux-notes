---
devices: [PKM110, TB710FU]
component: LibreOffice's GTK4 interface (gtk4 VCL plugin)
status: workaround-tested
---

# LibreOffice with the GTK4 interface crashes the first time it starts

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350<br>
▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** with a new profile and `SAL_USE_VCLPLUGIN=gtk4`, LibreOffice ends with "Unspecified Application
  Error", or crashes just after its window opens. Later starts work.
- **Cause:** LibreOffice converts its GTK3 dialogs to GTK4 as it runs. For the Welcome dialog it writes an
  invalid description, GTK rejects it, and LibreOffice then uses a dialog that doesn't exist.
- **Fix:** in LibreOffice: make its GTK4 dialog converter replace an existing `type` attribute instead of
  adding a second one (not tried).
  - **Workarounds for users:** start it again, or use the default GTK3 interface, which isn't affected.

## What to do

This is a LibreOffice bug and doesn't depend on Android. It only concerns people who chose the `gtk4`
plugin, because LibreOffice doesn't pick it by itself.

**In LibreOffice,** make the converter in `vcl/unx/gtk4/convert3to4.cxx` replace an existing `type`
attribute instead of adding a second one.

**As a user,** to avoid the crash on new profiles, set `org.openoffice.Setup/Product/WhatsNew` to `false`,
which skips the Welcome dialog. It can go in the profile's `registrymodifications.xcu`, or for every user in
an `.xcd` file in `/usr/lib/libreoffice/share/registry/`. Avoid **Help ▸ What's New** too, since it opens
the same dialog.

## How to check

Start LibreOffice on an empty profile, twice:

```sh
SAL_USE_VCLPLUGIN=gtk4 soffice -env:UserInstallation=file:///tmp/lo-test
```

Only the first start crashes.

## Details

The dialog is `cui/ui/welcomedialog.ui`. One of its buttons has both `pack-type` set to `end` and
`secondary` set to `True`. The converter turns each into a `type`, giving `<child type="end" type="start">`.
GTK answers "attribute 'type' given multiple times for element 'child'" and loads nothing from the file. The
crash is a null pointer in the constructor of `SfxTabDialogController`.

Calc's `conditionaleasydialog.ui` has the same combination, so it may crash as well. That wasn't tried.

## Tested on

- LibreOffice 26.2 on Ubuntu, in xp. On one new profile, the first of five starts crashed and the other four
  ran.
- With `WhatsNew` off, new profiles started on both devices.
- The converter was the same on LibreOffice's main branch on 2026-10-06. It hasn't been checked since.

**Also searched as:** GtkBuilder
