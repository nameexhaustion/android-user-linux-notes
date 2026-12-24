---
devices: [TB522FU, TB710FU]
component: ZUI auto-start manager
status: workaround-tested
---

# Lenovo's ZUI won't start a stopped app when another app asks for its data

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5)<br>
▤ Lenovo TB710FU · Android 16

- **Symptom:** one app can't reach another app's content provider or receiver, most often right after the other
  app was updated. The log says "process is bad".
- **Cause:** the target app has no running process, and ZUI's auto-start manager refuses to start one for a
  caller in the background.
- **Fix:** in the app that asks: start one of the target app's activities first, then ask the provider again.
  - **Workarounds for users:** open the target app once from its icon.

## What to do

**If you develop them:**

1. Ask the provider as usual. If you get no provider back, the request never reached the app.
2. Start an activity in the process that hosts the provider. It needs no window and can finish at once.
3. Ask the provider once more. Don't repeat a request that did reach the app.

- **Mind the process.** If the provider has its own `android:process`, a running main process doesn't help. The
  activity needs the same `android:process`.
- **Protect the activity.** If only adb needs it, require the `DUMP` permission, which the adb shell has.
- **Check that it opened.** After one refusal, ZUI also blocked two activity starts from the asking app, although
  `startActivity` returned normally. A start from the adb shell worked.

**If you use the apps:** open the app that doesn't answer from the launcher, then try again. An update stops an
app's processes, so you may need to do this after each update.

## How to check

Reproduce the failure, then run `adb logcat -b all -d`. Look for a refusal from `ZuiAutoRunManager` that names
your provider, followed by "process is bad" from `ContentProviderHelper`.

`adb shell content read --uri <uri>` isn't a reliable test by its exit code. It returned 0 with empty output, and
the error was only on stderr.

## Details

Two small test apps were each opened once and then updated. Neither had a running process, and Android didn't mark
them as stopped.

| Who asked first after the update | Result |
|---|---|
| An app in the background | Refused |
| An app that ZUI counted as being in front | The process started and answered |

A receiver for `MY_PACKAGE_REPLACED` in the target app made no difference. ZUI refused to start that receiver too.

## Tested on

- The two test apps, and the provider of a real app asked from the adb shell. There the activity was started
  once from that shell, and the second request was answered. Waking the provider from an ordinary app wasn't tried.
- The case with a separate process was seen in the log. Its remedy was not run on the tablet.
- On the TB710FU, in October 2026, ZUI refused to start an updated app's own receiver for `MY_PACKAGE_REPLACED`. A provider
  wasn't tried there.

**Also searched as:** autostart · cold start
