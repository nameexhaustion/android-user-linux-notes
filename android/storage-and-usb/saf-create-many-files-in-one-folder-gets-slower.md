---
devices: [SM-S731B]
component: Android Storage Access Framework, ExternalStorageProvider
status: workaround-tested
---

# Creating many files in one folder through Android's file picker gets slower with every file

📱 Samsung SM-S731B · Android 17 (One UI 9) · Exynos 2400 · Xclipse 940

- **Symptom:** an app copies thousands of files into a folder the user picked (Storage Access Framework, SAF).
  Each new file takes longer than the one before.
- **Cause:** the app lists the whole folder before each file to see whether the name is taken.
  `DocumentFile.findFile()` does that too. For 5,000 files that adds up to 12.5 million rows.
- **Fix:** in the app: list the folder once, remember the names, and keep that list up to date yourself.

## What to do

1. List the folder once and keep the names in a set.
2. Create the file with `DocumentsContract.createDocument()`, and add the name to the set.
3. **Compare the name you got with the one you asked for.** Android's own storage provider never overwrites.
   If the name is taken, it creates `name (1)` instead. Delete that file, list the folder again and decide.
4. Renaming works the same way: if the target exists, you get a different name.

To look up one name in Android's own storage provider, you can build its document id: the folder's id, `/`, and
the name. Do this only for the authority `com.android.externalstorage.documents`. If the file is missing, the
query throws an `IllegalArgumentException`.

## Details

| Work | Rows read before | Rows read after |
|---|---|---|
| 5,000 files created | 12,497,500 | 0 after the first listing |
| 1,000 files created and renamed | 1,505,501 | 3,001 |

A remembered name takes roughly 63 to 129 bytes of memory.

**Each call is slow by itself, too.** Typical times on a TB336FU (Android 15) with a FAT32 USB stick:

| Call | Median |
|---|---:|
| Look up one file | 5.9 ms |
| Create a file | 17.8 ms |
| Create a folder | 35.8 ms |
| Rename | 20.6 ms |
| Delete a file | 10.4 ms |
| Open for reading and writing | 2.9 ms |
| List 1,000 files with all details | 56.9 ms |

So one listing costs about as much as ten lookups. Once a file is open, reads and writes go straight to the kernel's file
system.

## Tested on

- The rows were counted with a test copy of the provider on a computer on 15 December 2026. We have no timings
  from a device.
- That the provider never overwrites was checked on the SM-S731B on 16 December 2026, and read in Android's
  source for versions 13 to 16.

## References

- [DocumentsContract](https://developer.android.com/reference/android/provider/DocumentsContract)

**Also searched as:** slow copy
