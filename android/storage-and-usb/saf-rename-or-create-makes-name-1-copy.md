---
devices: [TB336FU, SM-S731B]
component: Android's Storage Access Framework (ExternalStorageProvider)
status: reproduced
---

# renameDocument or createDocument makes "name (1)" instead of replacing the file or failing

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57<br>
📱 Samsung SM-S731B · Android 17 (One UI 9) · Exynos 2400 · Xclipse 940

- **Symptom:** an app saves or renames a file through Android's file picker access, and a file called
  `a (1).txt` appears beside the old `a.txt`.
- **Cause:** if the name is taken, Android's storage provider chooses a free one and reports success.
- **Fix:** in the app: read the name of the document you get back, and undo the operation if it isn't the one
  you asked for.
  - **Workarounds for users:** rename the file by hand.

## What to do

1. Use the URI that `renameDocument` or `createDocument` returns. The old one is no longer valid after a rename.
2. Query its `COLUMN_DISPLAY_NAME` and compare.
3. If the name differs, delete the document you just created, or rename it back, and report that the name is
   taken.

Don't build a "replace the old file" or "create only if missing" on top of this. Another app can take the name
between your check and your call. An empty answer to a query for the name can also mean that the provider
failed.

## What the provider does with names

| You ask for | Result |
|---|---|
| Rename `b.txt` to `a.txt`, which exists | `a (1).txt` |
| Create a document `case.txt`, which exists | `case.txt (1)` |
| A name that differs only in upper and lower case, on FAT32 | counts as taken |
| `a:b.txt` | `a_b.txt` |
| A name with a dot at the end | the dot is dropped |
| `moveDocument` into a folder that has the name | `IllegalStateException: Already exists`, and both files stay |

## Tested on

- ▤ Lenovo TB336FU, on 28 November 2026, with a FAT32 USB stick: everything above.
- 📱 Samsung SM-S731B: creating and renaming only. The calls came from the adb shell instead of an app.
- Both use Android's own provider for local storage. A cloud storage app may behave differently.

## References

- [`DocumentsContract`](https://developer.android.com/reference/android/provider/DocumentsContract) in Android's
  reference.
- AOSP: [FileSystemProvider.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/com/android/internal/content/FileSystemProvider.java)
  asks for a unique name (`buildUniqueFile`) on both create and rename.

**Also searched as:** SAF · duplicate file
