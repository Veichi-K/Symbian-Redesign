# Architecture / 架构方向

- Historical route: ARM32 EKA2 guest + SYBORG-derived QEMU device model + host-side E32 build/inspection tools. October results are evidence on that configuration only.
- Current direction: reuse existing Symbian source and upstream progress wherever compatible; distinguish kernel architecture, userland ABI, device adaptation and GUI. Modern ARM64 kernel research is separate from historical ARM32 results. An ARM64 kernel is not proof of a fully 64-bit user space.
- Target: a general-purpose Symbian core that can be built reproducibly and run on modern hosts (Windows and eventually mobile/Android). Nokia N97/S60 customization is later work, not the current core definition.
- Acceptance: recorded build inputs, artifact identities, actual guest execution, isolated tests, explicit failure/unsupported states, and separate evidence for kernel, IPC, storage, graphics and application compatibility.

历史分支与上游分支分别记录来源，不直接混合固件或将宿主运行当作客体启动。当前不提供可刷写固件或完整可用系统。

## 已测组合 / Tested configuration · 2026-12-22

QEMU virt (TCG, GICv3) → EKA2 AArch64 ILP32 → ARM32 E32 → file service and shell → isolated clients.

Two kernel images shared one user ROM section. A separate read-only FAT32 volume supplied the probes. Window mode queries and off-screen bitmap operations do not establish a visible desktop. [Inputs and evidence](devlog/2026-12-22-guest-results.md).

两个内核镜像共用相同用户 ROM 段，验证程序来自独立只读 FAT32 盘。窗口模式查询和离屏绘图的证据止于图形服务层。
