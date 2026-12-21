# PCB redesign 03 · The board grew by 18 mm. Why did the holes move 27 mm apart?

**[Download both Altium projects and the DXF](https://github.com/knitpcb/pcb-case-03/raw/refs/heads/main/PCB-03-64CH-AD.zip)** · [Watch the 44-second case](https://www.youtube.com/shorts/B-JC6El8L6s) · [中文说明](#中文说明)

Set the **lower mounting hole H2** of the new 64-channel monitor over its original post. H1 misses the other post by **27 mm** along the length of the board. The drawing actually calls for that change. The animation uses the old spacing as a reference, with H2 aligned. It does not show a defective board or a physical fit test.

| Dimension in mm | Before | After |
| --- | ---: | ---: |
| Width × length | 85 × 168 | 47 × 186 |
| Top edge to H1 | ≈5 | 8 |
| Bottom edge to H2 | ≈20 | 8 |
| H1 to H2, centre to centre | ≈143 | 170 |
| Mounting hole diameter | 3.2 | 3.2 |

### Check it in Altium Designer

1. Extract the ZIP. Open one folder at a time. In each folder start with `02-VI_Detection_64CH_V02.PrjPcb`, then open `VI_Detection_64CH_V02.PcbDoc`. The two files retain the original naming convention.
2. Measure between the centres of **H1** and **H2**. Their separation is the board length minus the two end margins. The margins shrink from 25 to 16 mm, so the 18 mm increase in length adds **18 + 9 = 27 mm** to the pitch.
3. In `02-after/mechanical/V03_BoardOutline_mm.dxf`, find the two circles on MOUNTING_HOLES. Their centres are at (23.5, 178) and (23.5, 8) mm. Subtract the Y values to get 170 mm.
4. Compare U14 and U15 with the bottom layer visible. Both start on the bottom. U14 stays there and U15 moves to the top. Each revision contains 236 components. The 604 pad-to-net assignments match between revisions.

For an independent check, run `python verify.py` inside the extracted directory using Python 3. It checks the file hashes, recomputes both pitches from the included measurements and parses the mechanical drawing. Recheck the PcbDocs in Altium for a separate measurement.

### 中文说明

[下载两版 AD 工程和机械图](https://github.com/knitpcb/pcb-case-03/raw/refs/heads/main/PCB-03-64CH-AD.zip) · [B站视频](https://www.bilibili.com/video/BV1rHUozNEsT/)

同一块 64 路电压检测板，板宽从 85 mm 缩到 47 mm。把新版下孔 H2 对齐旧安装柱，再量上孔 H1。板长增加 18 mm，两端留边合计从约 25 mm 减到 16 mm，孔距就从约 143 mm 增至 170 mm。新版符合随附机械图。视频用旧安装柱做三维对照，没有做实物装机测试。

解压后分别打开 `01-before` 和 `02-after` 中的同名工程。先量 H1 到 H2 的中心距，再对照新版的 DXF。U14 仍在背面，U15 改到正面。板框与孔位测量采用左下角为原点，单位为毫米。

### Scope / 使用范围

The archive includes schematics, PCB documents, local power-pad libraries, a mechanical drawing and measurement data. Machine-specific file paths were removed. The checks cover geometry and pad assignments. Repeat project compilation, DRC, routing, manufacturing and enclosure checks before fabrication.

工程仅用于学习复核，已清理本机路径。所列检查不覆盖可制造性、信号质量或整机装配。投产前请独立完成工程编译、设计规则和装配复核。
