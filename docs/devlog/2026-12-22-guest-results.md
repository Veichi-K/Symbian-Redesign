# ARM64 内核与 ARM32 用户态 / ARM64 kernel and ARM32 user space

实验日期为 2026-12-20 至 22 日，独立复核与发布为 2026-12-22。 / Experiments ran on 20–22 December 2026. Independent review and publication took place on 22 December.

在限定的 QEMU 虚拟机中，两个 AArch64 内核镜像均进入文件服务与命令行，能够运行 ARM32 E32 程序。本次独立复跑八项，只读盘与镜像的输入哈希均未变化。这里公布测量值、失败边界和输入身份。没有随附可运行系统。

Both AArch64 images reached file services and a command shell in QEMU and ran ARM32 E32 programs. All eight repeat runs preserved their input hashes. This note provides measurements and input identities. Running the guest requires separate build inputs and images.

## 两个镜像 / Two images

使用 [NeoSymbian 固定版本](../upstream/UPSTREAM.md) 的构建器与内核。A 为带构建标识的集成基线。B 包含本项目的只读块设备协商、块访问检查和介质属性修改。两个 17,938,444 字节镜像在偏移 0x300000 起共用相同的 14,792,716 字节用户 ROM。对照重链接也改变了内核区字节，不能将每个行为差异归因到某一行修改。

The [pinned build and kernel](../upstream/UPSTREAM.md) underpin both images. A is the integrated baseline with a build label. B adds read-only feature negotiation, block access checks and media reporting. Their user ROM sections are byte-identical from offset 0x300000. A control relink also changed kernel bytes, limiting causal attribution.

| Input | SHA-256 |
|---|---|
| A | d0af3d89a165d6a13b737c134a0aaeaf52895862bbd1deed004e65a1afc06fcf |
| B | 0fb028934dc8f1f60cbc51479723efdda149f347940c696a184ac9a69ac6a30c |
| User ROM section | 060debf4313d0c88b6700fa2c9ce03d5ea8bca2394d61c9ee522118282af82c1 |
| C++ runtime used for exception tests | 95e6c971cf461beb6554a7870e300a68372f1eeae8a62ca5344c4da071ed9d4c |

## 八次独立复跑 / Eight repeat runs

macOS · QEMU 11.1.4 · virt / GICv3 · TCG · Cortex-A55 × 4 · 512 MiB · ARM64 ILP32 kernel · ARM32 E32 user space · legacy virtio-mmio · read-only virtio-blk · no networking

每次单独启动，核对发送命令、两路串口、实际载荷和返回提示符。采集结束由宿主发送 SIGTERM，QEMU 返回 0。此退出方式没有测试来宾关机。

Each test started separately. Review covered transmitted commands, both serial streams, payload checks and return to the shell. The host ended capture with SIGTERM. QEMU returned 0. Guest shutdown remains untested.

| Image | Test / 项目 | Observation / 观测 |
|---|---|---|
| A | Cross-DLL exceptions / 跨库异常 | Catch-all, wrong-type fallthrough, same-object rethrow. DLL/EXE destructors 3/5. 捕获、错型落空、同对象重抛，析构各执行一次。 |
| B | Media / 介质 | C FAT volume 132,135,936 B, attribute 0x8. Z read-only. E query warning. C 和 Z 报写保护，E 查询告警。 |
| B | Window mode and FBS / 窗口与图形 | 539×1079 mode. 64×64 off-screen bitmaps, pixel and text checks, 16,384 B identical after BitBlt. 离屏位图复制逐字节一致。 |
| B | BMP | ECom 0x101f45af, 4×4 decode, 16/16 RGB pixels. 解码像素全部匹配。 |
| B | PNG | ECom 0x101f45c8 / 0x101f45fe. 4×4 decode → 118 B encode → decode. 两次均为 16/16，RGB FNV 068bdc75。 |
| B | Memory streams / 内存流 | 58 B round trip, EOF -25, dictionary root 3, missing UID checked. 堆分配计数 19→19。 |
| B | XML | Six callback phases, two attributes (mask 3), nine UTF-16 code units, FNV 49786e77. 回调次序和文本校验通过。 |
| B | Async IPC / 异步通信 | Two processes, pending request, delayed completion, one RunL, 15 transformed bytes, FNV c87070a3. 两进程经延迟回调完成，服务退出码 0。 |

### 归档复核 / Archived evidence

另核对八组原始记录、双 FAT 和盘内程序。A 上验证了父子进程退出值 26、同步 IPC 的 15→22 字节回传、动态库序号 1 返回 4407、31 字节文件读回、定时器触发与取消、模块内外类型捕获、介质查询以及 find、cat、variant 三项原生命令。同盘对照中，A 的 C 卷属性为 0x104，B 为 0x8。

Eight additional runs on A were checked against original serial evidence, both FAT copies and program bytes. These covered process exit 26, synchronous IPC (15→22 bytes), DLL ordinal 1 returning 4407, a 31-byte file read, timer firing and cancellation, local and cross-module typed catches, drive reporting, and the native find, cat and variant commands. The same test volume reported 0x104 on A and 0x8 on B.

### 未通过与未测 / Failed and untested

- CenRep 与 AppArc 在 B 的只读环境中返回 -21，未取得配置值或可用的应用注册服务。 / CenRep and AppArc returned -21 on B. Configuration retrieval and application registry readiness remain blocked.
- 首批审查只核对了 BAFL 构建与资源结构，后续运行见文末增补。 / The first review covered the BAFL build and resource structure. See the later runtime supplement below.
- 未证明持久写入、完整 C++ ABI、任意图片兼容、可交互的 N97/S60 桌面或现代设备适配。 / Persistence, full C++ ABI coverage, arbitrary images, an interactive N97/S60 desktop and modern device support remain open.

## 复跑输入 / Repeat-run inputs

下表为解压后独立盘的 SHA-256。哈希用于对照已有输入，无法据此恢复镜像。 / These hashes identify the raw test volumes after decompression. They allow comparison with independently held inputs.

| Test | Raw disk SHA-256 |
|---|---|
| Exceptions | 4cc54634aa288fee78902a71ce95207d8da9b04459ab2bef5a1e0932d2507285 |
| Media | fd1c1fbae7d9443d568652641664eed5e408b58a1d2e5942d9d5d5cc01a5dd51 |
| Graphics | eee986087c3d25d566a1c7b8f9bf0a1ce1f46f05c9d04dba45c5dae2a8d11bb6 |
| BMP | 0496afa535dc5b92951af5a6802ee502c2248141729dd1a50e2f169e1ce71901 |
| PNG | 05354d213183057872a4eb296b1ae5798c0aca6539c704c5746c17e2812e2315 |
| Streams | 213b30303ac4e5b7ac091e879acad82ebe1e9d1994dc5e4004a37200de8a874c |
| XML | 1482af8dd0aa4ccf42a381aa9ae25bfd70a98c911b810d323af4335e49293ffc |
| Async IPC | fc41058db9b62d2f7109b7c9b957bce23dc9e8a610f5f513520147793eb01a74 |

仅发布研究事实，未新增许可。 / Research observations only. No new license grant. See the [license register](../../LICENSES/LICENSE-GRANTS.md).

## 同日增补 · BAFL 只读资源 / Later on 22 December · BAFL resource reads

首批八次复跑结束后，另一次独立只读复跑补齐了 BAFL 的运行证据。镜像 B 从 ROM 资源中读取版本 4 的签名，链接值 0x5e029001，偏移 0x5e029000。对一个 58 字节的合成资源文件，读取到数值 0x12345678、标志 0x45ab，以及解压后 10 个 UTF-16 码元，FNV 0xe3b66fc0。缺失的相对资源 ID 3 返回 -1，程序回到命令行。

After the initial eight repeat runs, a separate read-only repeat on B verified a version-4 ROM resource signature and the numeric fields and compressed Unicode text of a 58-byte test resource. The ten UTF-16 code units produced FNV 0xe3b66fc0. Missing relative resource ID 3 returned -1 and control returned to the shell. The host verified both input hashes after capture.

| Input | SHA-256 |
|---|---|
| Additional raw disk | 5c1c0ace0c42e035e50ef56f8c52f8aec71a4999e16af5a49bf513044c1fef7e |
| E32 test program | 66eef873694a614cb3664f978e287b09dd2c54df701c97de8289f5df6da24441 |
| Synthetic resource | becd72fe644d47c278783626f15dc01782d9f820b8f5a6bca770d9128df4722e |

绝对资源 ID、语言回退、应用注册和写入仍未验证。 / Absolute resource IDs, language fallback, application registration and writes remain unverified. This supplement adds no software, resources or license grants.
