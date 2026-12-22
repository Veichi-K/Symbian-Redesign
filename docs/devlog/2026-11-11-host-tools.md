# 三个独立宿主工具 / Three independent host tools

原验收为 2026-11-11。本次复核与公开为 2026-12-22。 / Originally reviewed on 2026-11-11. Rechecked and published on 2026-12-22.

这些工具服务于早期 ARM32/SYBORG 实验。此次复核以历史签收文件的 SHA-256 为准，另用合成输入和后续样本检查边界。下表日期指工具本身，后来的输入不属于 11 月实验。

These utilities supported the ARM32/SYBORG experiments. We matched the accepted source hashes, then tested boundaries with synthetic inputs and later samples. The new test inputs belong to the December review.

| 工具 / Tool | 12 月复核 / December checks | 范围 / Scope |
|---|---|---|
| SR-032 UART | 14 个切分位置得到一致渲染 / 14 stream splits rendered identically | 固定字符网格和部分 VT100 指令 / Fixed grid and a VT100 subset |
| SR-033 FAT16 | 读取三字节样本，拒绝可写流和不一致的 FAT 副本 / Read a three-byte file and rejected a writable stream and diverging tables | 64 MiB 合成盘、512 字节扇区、短名 / Synthetic 64 MiB volume, 512-byte sectors, short names |
| SR-068 E32 | 两个 ARM32 样本返回 45 和 29 个重定位字，截断输入被拒 / Two ARM32 probes returned 45 and 29 relocation words. Truncated inputs were rejected. | 未压缩 E32V 的限定布局 / A restricted uncompressed E32V layout |

## 一项兼容性限制 / A compatibility limit

SR-068 假定导入表位于数据段之后。后续运行库样本将导入表置于字节区间 [27196, 27287)，数据段置于 [27288, 27296)。工具报重叠，独立区间检查确认二者分离。保留原工具的范围限制。

SR-068 expects metadata after the data section. A later runtime placed imports at bytes [27196, 27287) and data at [27288, 27296). The tool rejected that ordering. An independent check found disjoint ranges. This limits the tool's coverage.

## 原始源码摘要 / Accepted source SHA-256

| Tool | SHA-256 |
|---|---|
| SR-032 | 799d437e65004fca6d539a79a0d04d415c120a7ec4d2f6a579f1f9387cf35f4e |
| SR-033 | ee5e21f6795fb91cb6b6c7861746c0fc0416be9f97b33233f8db1913315afc5a |
| SR-068 | 37e2732a31647eacb90141c6c4d66fc899d25725246ccf3982ad7ccaa216c24b |

可直接复核的独立组件是 [E32 验证器](../../independent/e32-tooling/e32strict/)。按其说明运行的 19 项公开合成测试全部通过。上表工具仅公开测量记录，未提供源码或新增许可。

The separate [E32 validator](../../independent/e32-tooling/e32strict/) passed all 19 public synthetic tests again. The three tools above are documented as observations only. Their source is withheld. This record adds no license grant.

## Source release supplement · 2026-12-22

After the documentation-only release above, the maintainer approved the three historical tool source files and the separate SR-064 graphics bridge ABI header. Their bytes match the accepted hashes. See [boot/kernel](../../results/system-reconstruction/boot-kernel/), [storage](../../results/system-reconstruction/storage-filesystem/), [loader/runtime](../../results/system-reconstruction/loader-runtime/) and [graphics](../../results/system-reconstruction/graphics-windowing/). The source release does not include the private inputs or test corpus. [Explicit license scope](../../LICENSES/LICENSE-GRANTS.md).
