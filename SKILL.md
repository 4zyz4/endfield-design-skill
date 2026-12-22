---
name: 终末地平面设计 (Endfield Graphic Design)
description: 以《明日方舟：终末地》官方视觉为蓝本的平面设计技能。用于制作/改版具有“终末地风格”的海报、KV、干员档案卡、研发通讯栏目页、暗色终端警告屏、版本日历、活动网页、PPT/社媒图、UI 卡片等。触发词：终末地风格、Endfield style、终末地平面设计、信号黄、工业科技档案风、蓝图栏目页、干员档案卡、危机合约红黑、暗色终端 HUD、墨金国风、故障拼贴、套准色条、给海报/KV/卡片/排版做成终末地味。内含实测色板、字体系统、8 个子风格配方、3 套可直接改的 HTML 模板，以及 149 张参考图索引与图库抓取脚本。
---

# 终末地平面设计 · Endfield Graphic Design

本技能把 798 张《明日方舟：终末地》资源图（2026 年 9 个相册）里反复出现的版式、配色、字体、图形语言，压缩成**可执行的平面设计规则 + 可复用模板**。

## 何时使用

- 用户要海报 / KV / 横版或竖版主视觉 / 社媒图 / 活动页 / PPT 封面 / 信息图 / 卡片，并希望是「终末地风格」「工业科技档案风」「信号黄」「方舟味」。
- 用户明确提到：干员档案卡、研发通讯、危机合约、暗色终端警示屏、版本日历、墨金国风、故障墨迹拼贴、版本前瞻贴纸风。
- 用户给了一张图问「怎么改才有终末地味」。→ 先读 `references/style-guide.md` 第十、十一节，再按下方流程改。

不适用：写实摄影、温馨文艺、儿童插画、极简奢侈品风。

## 风格五句话（先记住这些）

1. **双基底**：白纸方格纸 `#F2F2F0`（含 4.5% 黑网格）或黑屏终端 `#0A0A0A`，不要米色/奶油底（墨金主题除外）。
2. **单强调色 ≤15%**：默认信号黄 `#FFFF0E / #FFFD3E / #FFF15F`；其余全是黑白灰（实测中位高饱和占比仅 6.6%）。
3. **黄带 + 压边巨字**：贯穿全幅的纯黄横带，超大 900 字重纯黑标题贴边甚至被裁切——最一眼认出的骨架。
4. **极端层级 + 硬边**：巨字 120–260px、正文 24–32px、等宽元数据 10–14px；斜切、三角、警示条纹、0–4px 圆角、无软阴影。
5. **档案细节与印刷残留**：`// ARKNIGHTS:ENDFIELD`、`[ ]`/`「」`、`10 / 15`、幽灵描边/斜线大字、等距线稿+虚线引出线数字圆标、半调网点、套准色条（品红 `#F82CA9`/薄荷 `#5EFECF`/黄 `#FAFA3F`/黑）。

完整论证、比例、部件库、反模式见 **`references/style-guide.md`**（必读）。

## 第一步：选子风格与画幅

| 代号 | 子风格 | 用在什么场景 | 基底/主色 | 参考图号 |
|---|---|---|---|---|
| **S1** | 经典信号黄（档案/蓝图）**默认** | 海报、KV、档案卡、栏目头图、PPT | 白纸 + 黄 `#FFFF0E`/`#FFFD3E` | `0101-009` `0101-027` `0101-120` |
| **S2** | 暗色终端（警戒/HUD） | 故障/警告/系统界面/倒计时预告 | 黑屏 + 琥珀黄 + 白 | `0128-118` `0128-119` `0128-116` |
| **S3** | 危机红黑（硬核/对抗） | 高燃活动、赛事、限定宣发 | 红黑 + `#C7222F`/`#EA0737` | `0522-044` `0522-020` `0522-036` |
| **S4** | 故障墨迹拼贴（实验/叙事） | 挑战玩法、世界观、概念稿 | 灰白 + 墨黑 + 电光蓝/青/红块 | `0716-034` `0128-257` `1015-0134` |
| **S5** | 东方墨金（国风/雅致） | 国风版本、节令、文化联动 | 宣纸米白 + 墨黑 + 金 `#DBC17B` + 群青点 | `1015-0066` `1015-0059` `0716-030` |
| **S6** | 活力橙（轻快/庆典） | 版本前瞻、周年、综艺、福利 | 橙黄流体 `#FF8702` + 撞色贴纸字 | `1125-0009` `1125-0024` `1125-0025` |
| **S7** | 冷青冰蓝（清冷/水/雪） | 春季、水/雪主题、治愈系 | 白/灰 或 深蓝 + `#69A7C9`/`#477AC3`/`#16457A` | `0411-003` `0301-029` `0902-001` |
| **S8** | 节庆红金（年味/客栈） | 春节、中秋、庙会、限定皮肤 | 米白 + 朱红 + 金 + 墨绿 | `1015-0012` `1015-0023` `1125-0005` |

- 不确定就选 **S1**。一次只选一个主子风格，最多加一种调味元素（如 S1 + 少量青色错位重影）。
- 画幅：横版 KV `1920×1080`（或 2560×1440）；竖版档案卡 `1080×1920`；方图 `1080×1080`；长图宽 `750–1080`。库里常见尺寸：2800×1752、3440×1440、1920×1080、3840×2160、1080×1920。

## 第二步：取色

用 `references/palette.md`（人读）或 `references/palette.json`（含渐变/实测统计）。最常用 token：

```css
--ink:#0F0F0F; --charcoal:#2C2B2A; --slate:#404040; --gray:#808282; --line:#D0D1CF;
--paper:#F2F2F0; --paper-hi:#F8F8F6; --white:#FFFFFF;
--signal:#FFFF0E; --signal-2:#FFFD3E; --signal-soft:#FFF15F; --hazard:#F2DF16;
--red:#C7222F; --red-glow:#EA0737; --red-deep:#87121D; --red-ink:#1E0202;
--gold:#DBC17B; --ultramarine:#295ED9; --orange:#FF8702; --purple:#774DDD; --mint:#55D9D4;
--ice:#69A7C9; --azure:#477AC3; --navy:#16457A;
--reg-magenta:#F82CA9; --reg-mint:#5EFECF; --reg-yellow:#FAFA3F;
```

铁律：**黄底只用黑字**（黄底白字是重罪）；红黑主题里红色只做发光、底纹大字、三角/徽章；墨金里群青 ≤5% 只做点阵/色条；贴纸风必须用**黑色斜切条承载白色主标题**压场。

## 第三步：排文字

- 中文巨字：`"Noto Sans CJK SC","Source Han Sans SC","PingFang SC","Microsoft YaHei",sans-serif`，900，字距 `-0.04em`，行高 `0.92`，可 `skewX(-6deg)` 或 `scaleX(.92)`。
- 英文巨字：`"Arial Black","Archivo Black","Liberation Sans Narrow",Impact,sans-serif`，全大写；斜体速度字用 `transform: skewX(-8deg)`（S2/S3/S4）。
- 等宽元数据：`"DejaVu Sans Mono","JetBrains Mono",Consolas,ui-monospace,monospace`，10–14px，字距 `0.12em`，带 `//`、`>>`、`[ 01 ]`、`NO.01 / 15`、`01.22`。
- 国风书法/宋体：`"Noto Serif CJK SC","Songti SC",SimSun,serif` 900（S5/S8）；贴纸圆体加白描边 6px + 黑色硬投影 6px（S6）。
- 字体资源不足时不要降级成默认衬线糊弄——保持 900 黑体 + 窄体英文 + 等宽三层结构，效果依然成立。

## 第四步：套模板（`templates/`，纯 HTML/CSS/SVG，无外部依赖）

| 模板 | 尺寸 | 子风格 | 结构 | 用法 |
|---|---|---|---|---|
| **`templates/kv-classic.html`** | 1920×1080 | S1（可切红/暗变体） | 白纸方格底 + 斜线幽灵 ENDFIELD + 黄带 + `[ 测试 ]：` 黑块 + 黄色括号巨字 + 等距夹具线稿/黄弯箭头/虚线标注 + 套准色条 | 复制后改 `.kicker`、`.title`、`.ghost`、`data-theme`（`classic` / `red` / `terminal`），替换 SVG 图解或放入自己的主视觉 |
| **`templates/operator-card.html`** | 1080×1920 | S1 竖版 | 黄带「干员档案」+ 左侧元数据 + 角色拼贴占位 + 四格信息条 + 灰条/黄条 + `[ 角色代号 ]` + 职业黑方块 + 台词 + 正文 + 套准色条 | 把 `.art` 里占位换成 `<img>`；改姓名、英文、编号、四格、正文即可出角色卡/人物介绍/产品档案 |
| **`templates/kv-terminal.html`** | 1920×1080 | S2 | 黑屏 + 等高线 + 琥珀六边形区域面板 + 斜体巨字 COMMUNICATION FAILURE + 橙色中文 + 微状态栏 | 改 `.alert-en` / `.alert-cn` / `.sub`、六边形标签；适合警告、停服公告、故障预告、活动倒计时 |

模板内 CSS 变量、注释均标注了“替换点”。不写代码也可让用户直接浏览器打开后截图。

## 第五步：渲染验证（本机可行）

已实测 Firefox 140 无头截图可用（必须带 `MOZ_HEADLESS=1 LIBGL_ALWAYS_SOFTWARE=1` 并使用独立 profile）：

```sh
export MOZ_HEADLESS=1 LIBGL_ALWAYS_SOFTWARE=1
mkdir -p /dev/shm/opencode/ffprof
firefox --headless --profile /dev/shm/opencode/ffprof \
  --screenshot /dev/shm/opencode/out.png --window-size=1920,1080 \
  file:///path/to/kv-classic.html
```

截图后用 `read` 工具直接看图自检；迭代到符合下方 QA 清单。若只需交付 HTML，跳过截图也可，但必须逐条对 QA。

- 出 2x 图：`--window-size=3840,2160` 配合模板根元素 `zoom:2` 或直接输出矢量浏览器打印。
- 不要依赖 pip/ImageMagick/Chromium；本机只有 ffmpeg、Python 标准库、Node、Firefox。
- 想看参考原图：先用 `scripts/fetch_library.py` 把图库下载到 `library/`（约 2 GB，不随仓库分发），再用 `scripts/make_contact_sheets.py` 生成拼版；`read` 工具可直接读本地图，`references/image-index.md` 按图号给出每个版式的看点。

## 第六步：自检（交付前逐条过）

- [ ] 缩小到 200px 宽：仍能一眼看到 **一个巨字标题 + 一个强调色色块 + 黑白灰主体**。
- [ ] 只有 1 个主题强调色（S5/S6/S8 除外），高饱和面积目测 5%–15%。
- [ ] 字号跨度 ≥6 倍：有 ≥120px 巨字，也有 ≤14px 等宽注释。
- [ ] 没有大圆角、软投影、毛玻璃、彩色渐变按钮、居中平庸排版。
- [ ] ≥3 种“档案语法”：`[ ]`/`「」`/`//`/编号/日期/准星/色带/幽灵大字/等距标注。
- [ ] 英文统一全大写；黄底黑字；红底无蓝字；对比度足够。
- [ ] 边距成网格；巨字裁切是有意的；底部有署名/版权占位。
- [ ] 未伪造官方 Logo/印章；发布文案注明“非官方同人/学习用途”。

详细反模式与 AI 生图提示词公式（第十二节）在 `references/style-guide.md`。

## 参考文件导航（均相对本 SKILL.md 所在目录）

| 文件 | 内容 |
|---|---|
| `references/style-guide.md` | **核心长文**：十条风格 DNA、八个子风格完整配方、字体系统、6 种版面骨架（含 ASCII 比例图）、部件库画法、图像处理、文案语气、工作流、QA、反模式、AI 提示词、版权 |
| `references/palette.md` / `palette.json` | 实测色板、比例统计、渐变/纹理 CSS、五套主题 token |
| `references/image-index.md` | 149 张代表图按 15 类编排：图号、库内相对路径、看点 |
| `scripts/fetch_library.py` | 从原站 JSON 索引 + CDN 下载 798 张参考图到本地 `library/`（不随仓库分发） |
| `scripts/make_contact_sheets.py` | 把本地库切成 5×4 拼版，每格标注 `MMDD-NNN` 图号 |
| `scripts/color_stats.py` | 复现 `palette.md` 里的像素统计（亮度分布、高饱和占比、主色、k-means 色板） |
| `scripts/render.sh` | headless Firefox 截图封装，`render.sh <html> <out.png> <w> <h>` |
| `templates/kv-classic.html` | S1 横版 KV 模板（1920×1080，支持 classic/red/terminal 三种主题） |
| `templates/operator-card.html` | 竖版档案卡模板（1080×1920） |
| `templates/kv-terminal.html` | S2 暗色终端警报模板（1920×1080） |
| `templates/previews/` | 5 张模板渲染预览图（`kv_classic.jpg`、`kv_red.jpg`、`kv_term.jpg`、`kv_terminal.jpg`、`card.jpg`），改模板前先看预期效果 |
| `assets/` | （预留）用户自己的 Logo、角色立绘、纹理素材放这里；模板用相对路径引用 |

**参考图库（不随仓库分发，约 2 GB）**：用 `scripts/fetch_library.py --out ./library` 从原站下载，结构为 `library/2026/<相册>/<文件>`，相册：`0101 0128 0301 0411 0522 0716 0902 1015 1125`（共 798 张含 9 张封面）。索引见 `references/image-index.md`。

## 版权红线

- 图库与其中角色/标志版权归 **Hypergryph（鹰角网络）** 所有；仅作风格学习与同人参考，**不得商用、不得二次打包分发图库、不得冒充官方**。
- 模板均使用通用占位品牌标（如 `FIELD NOTES`、`STUDY / ARCHIVE`）与虚构示例文案；正式使用时替换成用户自己的署名，不直接贴官方 Logo。
- AI 生图仅用于底图/肌理/角色占位，中文标题与元数据用模板叠加；不生成、不描摹官方角色并宣称为官方素材。
