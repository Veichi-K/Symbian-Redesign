# Choosing a document and returning home

## 从主页选择文档并返回

2026-12-25 · [Measurements](../../results/README.md) · [中文实测目录](../../results/README.zh-CN.md) · [Previous study / 上次实验](2026-12-24-directory-selection.md)

The viewer enumerated six files in a controlled read-only directory. It opened a valid document, handled malformed text, moved to page two and opened two more entries. Thirteen touches exercised the path back to the home view. Nine sets of screen samples checked the displayed state. This run used one worker generation.

查看器从受控只读目录列出六个文件。先打开正常文档，随后处理损坏文本，翻到第二页再选择两个条目。全程共 13 次触摸，核对 9 组屏幕采样，最后回到主页。这个会话只运行一代工作进程。

| Separate experiment / 独立实验 | Observations / 实测 |
|---|---|
| Short names / 短文件名 | 20 reads, 5 successes and 15 expected errors, including 10 invalid names / 20 次读请求，5 次成功、15 次预期错误，含 10 个非法名 |
| Two generations / 两代会话 | 8 reads and 2 shutdowns, 4 resources closed per generation / 8 次读、2 次关闭请求，每代回收 4 项资源 |
| Controlled document faults / 受控文档故障 | 4 faulty results withheld, 4 fresh sessions recovered / 4 次错误结果均未发布，4 次新会话恢复 |
| Image viewer / 图片查看器 | 40 touches in a home session. Two other runs used a delayed test worker / 主页会话 40 次触摸，另两次运行使用延迟替身 |

Both generations deliberately used the same sequence numbers. At 65,536 the low 16 bits are zero. Checking the generation and the entire sequence distinguishes a current reply from a previous one. The standalone client checked eight read replies and two shutdown replies. Each session reached process exit, emptied both queues and released its timer, queues and process handle before committing completion.

两代会话刻意复用相同序号。到 65536 时，序号低 16 位归零。核对代次和完整序号，才能判断应答是否属于当前请求。独立客户端核对了八次读取和两次关闭的应答。每代均先确认进程终态、排空双向队列，再关闭计时器、两条队列和进程句柄，最后记录完成。

### Verification and limits / 核验及限制

The tables cover 12 accepted recordings from 17 captures. The review compared 51 process starts with the disk contents and reproducible builds of 26 distinct applications and helpers. Two initial partial classifications changed after checking process IDs independently of name suffixes and restoring the boot context of a single-command check. A separate console check had assumed the wrong prompt. Five failed or incomplete captures remain excluded. The emulator exit code alone cannot establish success.

17 组记录中有 12 组通过复核，51 次程序启动对应 26 个可复编的应用与辅助程序。两组原先判为部分通过，分别经进程身份独立核对、单命令完整启动流复核后通过。另一个控制台判据误认了提示符。五组失败或不完整记录未入表。模拟器退出码不能单独证明功能通过。

The guest used the [existing NeoSymbian platform and tools](../upstream/UPSTREAMS.lock.tsv). These project measurements cover controlled inputs. Combined viewer restart, arbitrary file access, indefinite stalls, native window input and physical devices remain unverified.

客体沿用已登记的 NeoSymbian 平台与工具。本次项目测量限受控输入。查看器跨代重启、任意文件访问、永久失联、本机窗口输入与真机仍待验证。
