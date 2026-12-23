---
devices: [TB336FU]
component: Android runtime's java.nio.file.Files
status: workaround-tested
---

# NoSuchMethodError for Files.readString on Android 15, although the app compiles and lint is silent

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** the app crashes with `NoSuchMethodError` for `java.nio.file.Files.readString(Path)`.
- **Cause:** the tablet's runtime doesn't have the method. The SDK has it and documents it for API 33,
  so neither the compiler nor lint's `NewApi` check complains. Why the runtime lacks it wasn't traced.
- **Fix:** in the app: use `Files.readAllBytes` and decode the bytes yourself.

## What to do

```java
String text = new String(Files.readAllBytes(path), StandardCharsets.UTF_8);
```

`NoSuchMethodError` is an `Error`, so `catch (Exception e)` doesn't stop it.

Test newer `java.*` methods on a real device with the oldest Android version you support. Lint also
missed `Path.of` (API 34) and `Character.toString(int)` (API 35) in a project that supports API 33. To
find such calls, run `javap -c -p` over your class files and look up each method in the SDK's
`data/api-versions.xml`. That wouldn't have found `readString`, whose documented level looks fine.

## Tested on

- The TB336FU only. It crashed in two places of the same app, once at startup. After the change the app
  started.
- Other Android 15 devices weren't tried, so this may be specific to Lenovo's system.
