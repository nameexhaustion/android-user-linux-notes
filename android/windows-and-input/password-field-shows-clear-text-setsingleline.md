---
component: Android TextView, setSingleLine after setInputType
status: observed
---

# A password field shows the typed password in clear text

Android · EditText created in code

- **Symptom:** an `EditText` created in code has a password input type, but the letters stay visible.
- **Cause:** `setSingleLine()` was called after `setInputType()`. It installs its own text transformation, which
  replaces the one that hides the password.
- **Fix:** in the app: call `setSingleLine()` first.

## What to do

```java
field.setSingleLine();
field.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_PASSWORD);
```

A field with this input type and without the multi-line flag is already a single line, so you can also leave
`setSingleLine()` out. Or set `PasswordTransformationMethod.getInstance()` again as the last step.

## How to check

Type into the field on a device. `getTransformationMethod()` must return a `PasswordTransformationMethod`.

## Tested on

- Found in xp's own password dialog and corrected on 8 October 2026. The device wasn't recorded.

**Also searched as:** password visible
