---
devices: [TB710FU, PKM110, CPH2343]
component: Android tasks, permission dialogs and BiometricPrompt
status: workaround-tested
---

# Permission or fingerprint prompt hides behind the app's own window, and the app waits forever

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750<br>📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615<br>📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** an app with several windows asks for the camera or a fingerprint, but no prompt appears. What
  needs the answer hangs. In our tests, OBS never got the camera, and Chrome tabs stayed at "Loading…".
- **Cause:** the prompt belongs to an Activity that was started from the application, in a task of its own.
  Another window of the same app opened over it.
- **Fix:** in the app: start the Activity that asks from the one in front, in the same task, and bring it back
  when another window covers it.
  - **Workarounds for users:** look for the prompt as a second card in the recent apps screen. We didn't test this.

## What to do

1. **Start the asking Activity from the visible Activity,** without `FLAG_ACTIVITY_NEW_TASK`. Use a task of
   its own only when no window is open.
2. **Watch for covering.** While a question is open, if another of your Activities resumes, wait about 300 ms
   and bring the question's task to the front with `ActivityManager.moveTaskToFront()`.
3. **Treat a destroyed Activity without an answer as "denied",** so that nothing waits forever.
4. **Bring the covered window back** after the answer.

For `BiometricPrompt`, read the error code:

| Error | Meaning | Do |
|---|---|---|
| `BIOMETRIC_ERROR_CANCELED` | Android ended it, for example because a window covered it | ask again once resumed, at most 3 times |
| `BIOMETRIC_ERROR_USER_CANCELED` | the user said no | stop |

Declare `USE_BIOMETRIC` in the manifest. Without it, `authenticate()` throws a `SecurityException`.

## How to check

Remove the permission, start the program that needs it, and open another window of the app one second later.
The question must come back on top.

Linux programs can hide a prompt of their own: [Chrome never loads a page while the keyring's dialog waits](../../linux/apps/chrome-stuck-loading-hidden-keyring-dialog.md).

## Tested on

- Camera question, 6 October 2026: on the TB710FU and the PKM110 it opened over the window, and came back after
  a window had covered it.
- Fingerprint prompt, October 2026: it came back on top on all three devices. Asking again after
  `BIOMETRIC_ERROR_CANCELED` wasn't tested on a device.

## References

- [Tasks and the back stack](https://developer.android.com/guide/components/activities/tasks-and-back-stack)
- [BiometricPrompt](https://developer.android.com/reference/android/hardware/biometrics/BiometricPrompt)

**Also searched as:** camera permission
