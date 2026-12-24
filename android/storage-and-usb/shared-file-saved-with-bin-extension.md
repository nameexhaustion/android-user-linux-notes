---
devices: [YLE-W09]
component: Apps that send or receive files through Android's share sheet
status: observed
---

# A shared file arrives with ".bin" added to its name

▤ Honor YLE-W09 · Android 17 (MagicOS 11) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** you share a file whose name has no extension, such as the Linux program `geekbench7`, and the
  receiving app saves it as `geekbench7.bin`.
- **Cause:** the sender gives the type `application/octet-stream`, and the receiver adds the extension Android
  lists for that type, which is `bin`.
- **Fix:** in the receiving app: add no extension for `application/octet-stream`. In the sending app: give the
  type `*/*` when the extension is unknown.
  - **Workarounds for users:** remove `.bin` from the name of the saved file. Its contents are unchanged.

## In the receiving app

Adding an extension to a name that has none is useful: `Invoice` with the type `application/pdf` becomes
`Invoice.pdf`. But `application/octet-stream` only says that the file holds some bytes, so its `bin` tells the
user nothing. Make an exception for it:

```java
String ext = null;
if (type != null && !type.equalsIgnoreCase("application/octet-stream")) {   // its extension is "bin"
    ext = MimeTypeMap.getSingleton().getExtensionFromMimeType(type);
}
if (ext != null && name.lastIndexOf('.') <= 0) name = name + "." + ext;
```

`MediaStore` and Android's own storage provider make the same exception, so you can still pass them
`application/octet-stream` when you create the file.

## In the sending app

[Android's guide](https://developer.android.com/training/sharing/send) recommends `application/octet-stream` for
data of an unknown type, with `*/*` as a last resort, so many senders use it. `*/*` has no extension, which
leaves such a receiver nothing to add. Use it in both places:

- the type of the `ACTION_SEND` intent
- what your content provider's `getType` returns, because a receiver may ask the provider instead

## Tested on

- ▤ Honor YLE-W09, on 25 December 2026, from the adb shell:
  - `getExtensionFromMimeType` returns `bin` for `application/octet-stream`, and nothing for `*/*`.
  - `MediaStore` kept the names `mimeprobe7` and `mimeprobe.xyz` for new entries in Downloads with the type
    `application/octet-stream`.
- The `.bin` was seen when sharing from xp in November 2026. The receiving app wasn't recorded. An app
  that saves shared files, installed on this tablet at the time, lacked the exception. So did xp's own share
  screen.
- xp has sent `*/*` since 11 November 2026. Both receiving apps got the exception on 25 December 2026. Neither
  fix has been checked by sharing a file again.
- That Android's storage provider keeps the name was read in Android's source, not tested.
- Other receiving apps may choose names in another way.

## References

- AOSP: `splitFileName` in
  [MediaProvider's FileUtils.java](https://android.googlesource.com/platform/packages/providers/MediaProvider/+/refs/heads/main/src/com/android/providers/media/util/FileUtils.java)
  and in the [framework's](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/os/FileUtils.java),
  with the exception for `application/octet-stream`.
- AOSP: [mime.types](https://android.googlesource.com/platform/external/mime-support/+/refs/heads/main/mime.types)
  lists `bin` first for that type.

**Also searched as:** `.bin suffix` · `EXTRA_STREAM` · FileProvider · MIME type · file renamed · wrong extension
