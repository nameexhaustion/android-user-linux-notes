---
devices: [PKM110]
component: Arm's Vulkan driver r44p1, vkGetMemoryFdKHR
status: workaround-tested
---

# vkGetMemoryFdKHR reports success on Mali r44p1 but returns no file descriptor

📱 OPPO PKM110 · Android 16 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** Chrome's GPU process dies on a file descriptor that is closed twice, or a sync call fails
  with "Permission denied" on a file that has nothing to do with graphics.
- **Cause:** the driver returns `VK_SUCCESS` and never writes the descriptor, even for memory imported from
  a dma-buf. The caller then uses, and closes, whatever number was in the variable.
- **Fix:** in the calling code: set the variable to -1 first, and treat a negative value as a failure even
  after `VK_SUCCESS`.

## What to do

```c
int fd = -1;
VkResult r = vkGetMemoryFdKHR(device, &info, &fd);
if (r == VK_SUCCESS && fd < 0)
    r = VK_ERROR_TOO_MANY_OBJECTS;   /* the driver gave none */
```

If you imported the memory from a dma-buf, keep a `dup` of that descriptor and use it when you need one
later. A driver layer can do the same for programs above it.

## How to check

Call the function on imported memory with the variable set to -1. If it is still -1 after `VK_SUCCESS`,
the driver has this fault. Calling it through Android's own `libvulkan.so` gives the same result.

## Details

Mesa's Zink asks for the descriptor to synchronise a frame with the display. It didn't initialise the
variable, so it sent its sync request to an unrelated file and then closed it. That broke whichever part
of Chrome owned the file.

## Tested on

- Chrome with Mesa Zink in xp, and a small Android test program. With the kept descriptor and two other
  workarounds for this driver, Chrome's WebGL and hardware video ran.
- Other Arm driver versions weren't checked for this.

**Also searched as:** `VK_KHR_external_memory_fd` · `DMA_BUF_IOCTL_EXPORT_SYNC_FILE` · ScopedFD · double close
