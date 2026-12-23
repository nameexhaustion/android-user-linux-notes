[Field guide](../README.md) / [Projects](README.md)

# LLVM: known faults

Mesa's software renderer compiles its shaders with LLVM. xp carries no patch for it.

## In LLVM

| Symptom | Devices | Fix |
|---|---|---|
| [Programs crash in `eglCreateContext` on ARM64](../graphics/mesa/arm64-llvmpipe-stack.md) | TB522FU, YLE-W09, CPH2343 | Fixed in LLVM 22.1.5 |

## Met through LLVM

| Symptom | Devices | Fix |
|---|---|---|
| [Firefox's hardware video stops with SIGILL in llvmpipe](../graphics/mesa/llvmpipe-sigill-without-sve.md) | TB710FU | Fixed in Mesa 26.2.5 |
