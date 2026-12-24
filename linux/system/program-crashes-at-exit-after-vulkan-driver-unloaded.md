---
component: "Vulkan loader, drivers with a pthread key destructor"
status: observed
---

# A program crashes when it exits, after it used a custom Vulkan driver or layer

Linux with glibc · Vulkan drivers and layers

- **Symptom:** everything works until the program closes. Then it dies with a segmentation fault in glibc's cleanup of
  thread data, at an address where no library is loaded any more. Minecraft's Java process did this.
- **Cause:** the driver registered a cleanup function for each thread with `pthread_key_create`. The Vulkan loader
  unloads the driver in `vkDestroyInstance`, but the function stays registered. The next thread to end jumps into
  memory that is gone.
- **Fix:** in the driver or layer: link it with `-Wl,-z,nodelete`, so that it stays in memory.

## What to do

- Add `-Wl,-z,nodelete` to the link command of the shared library. This is also the cure if you don't control the
  code that sets the cleanup function, such as a runtime that you link in.
- Calling `pthread_key_delete` when the library unloads is the other way. It doesn't run the cleanup for threads that
  are still alive, so their data leaks.
- The same applies to any plugin that is loaded with `dlopen`, closed again, and uses thread cleanup.

## How to check

```sh
readelf -d libyourdriver.so | grep NODELETE
```

In a debugger, the crashing thread is inside glibc's thread cleanup, and the address it jumped to belongs to no
library in `info sharedlibrary`.

## Tested on

- xp's own Vulkan driver library, on 11 October 2026. The crash was located in Minecraft's Java process at exit. No
  test after the change was recorded.

**Also searched as:** dlclose · `-z nodelete` · SIGSEGV · thread exit · `__nptl_deallocate_tsd` · JVM crash
