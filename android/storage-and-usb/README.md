[Field guide](../../README.md) / [Android](../README.md)

# Storage and USB drives

Faults with files that Android apps open on behalf of other programs, and with USB drives that Android and an app both want.

| Symptom | Devices | Fix |
|---|---|---|
| [Scripts, symlinks and `chmod` don't work in shared storage or on an SD card](shared-storage-scripts-symlinks-chmod.md) | CPH2343, TB336FU | In the app: keep programs and projects in private storage. **Workarounds for users:** run `sh script.sh` |
| [A USB stick is missing under `/storage` although it is mounted](usb-drive-has-no-public-path.md) | TB336FU | In the app: use the Storage Access Framework. **Workarounds for users:** open it through Android's file picker |
| [Ejecting a USB drive or SD card kills an app](apps-killed-when-usb-drive-is-ejected.md) | TB336FU | In the app: open the drive's files in a separate process. **Workarounds for users:** close them before you eject |
| [After an app has used a USB drive directly, eject hangs or the drive can't be mounted](usb-drive-stuck-after-app-gives-it-back.md) | TB336FU, YLE-W09 | None known. **Workarounds for users:** on the TB336FU, unplug it and plug it in again |
| [Android takes a USB drive back as soon as an app calls `releaseInterface()`](android-remounts-usb-drive-after-releaseinterface.md) | TB336FU | In the app: close the connection without that call |
| [A 1 MiB USB transfer fails with `ENOMEM`, and the stick stops answering](usb-bulk-transfer-1-mib-enomem-stick-stuck.md) | TB336FU | In the app: at most 256 KiB per call. **Workarounds for users:** plug the stick in again |
| [Moving a file between `Download` and `Android/data` is slow](moving-files-to-android-data-copies-them.md) | CPH2343 | In the app: make temporary files next to their destination |
| [`ftruncate` fails with `ENOSYS`, or vim leaves old text at the end of a file](proxy-file-descriptors-ftruncate-enosys-vim-old-text.md) | TB336FU, YLE-W09 | In the app: pass on the provider's own descriptor. **Workarounds for users:** save to a new file |
| [Small writes through a proxy file descriptor are about 40 times slower](proxy-file-descriptors-slow-small-writes.md) | YLE-W09, TB336FU | In the app: pass on the provider's own descriptor, or write in pieces of 128 KiB |
| ["name (1)" appears instead of a replaced file](saf-rename-or-create-makes-name-1-copy.md) | TB336FU, SM-S731B | In the app: check the returned name. **Workarounds for users:** rename it by hand |
| [A shared file arrives with ".bin" added to its name](shared-file-saved-with-bin-extension.md) | YLE-W09 | In the receiving app: add no extension for `application/octet-stream`. In the sending app: use the type `*/*`. **Workarounds for users:** rename it by hand |
| [Deleting an "empty" folder also deletes files just added to it](saf-delete-directory-removes-new-files.md) | TB336FU | In the app: don't offer `rmdir` through this interface |
| [Creating many files in a picked folder gets slower with every file](saf-create-many-files-in-one-folder-gets-slower.md) | SM-S731B | In the app: list the folder once and remember the names |
| [`FileObserver` gets no events and reports no error](fileobserver-receives-no-events.md) | CPH2343 | In the app: one observer per folder, and check that the watch exists |

See also a stick that [hangs at the first write](../../devices/lenovo/lenovo-tb336fu-usb-stick-hangs-on-first-write.md) on a
Lenovo tablet, and [Linux's own drivers for USB drives](../../linux/file-systems/README.md).
