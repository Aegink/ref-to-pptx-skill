<a name="runtime-and-commands"></a>

# 运行指南与命令

以当前环境实际可用的工具和路径为准。需要 Python 3.12+、Node.js 20+、Playwright 和 Chromium 浏览器，以及参考稿所用的字体。检查图片和 PDF 时还会用到 Pillow 和 PyMuPDF。命令中的 `python` 和 `node` 可换成本机对应的可执行文件。

<a name="initialize-a-new-project"></a>

## 初始化新项目

有视觉参考时，先检查参考文件。只有简报时，从全稿视觉规范和逐页方案开始。

```sh
python scripts/inspect_reference.py reference.pptx --out private/reference-evidence.json
# Save and check authoring/style-profile.json before drafting the page plan.
python scripts/plan_project.py check-style --profile authoring/style-profile.json
python scripts/plan_project.py write --plan authoring/plan.json
python scripts/delivery_scope.py create --plan authoring/plan.json --file authoring/delivery-scope.json --basis "The user's requested full deliverable, reconciled against the outline"
# Build an isolated pilot with only the chosen canonical SVG and notes.
python scripts/build_html.py --spec authoring/pilot/deck.json --out work/pilot
```

先写逐页方案，再制作 SVG。命令会生成可读的 Markdown 大纲及素材与制作决定记录。制作配置需指向 `plan.json`、`style-profile.json`、SVG 源文件、演讲备注与布局约定。参考稿是图片时，应实际查看图像。检查脚本负责采集参考特征。脚本会拒绝对已有项目目录重复初始化。 [简报与逐页大纲](brief-and-outline.md) · [视觉规范与制作配置格式](style-schema.md)

在制作配置中加入 `"scope":"delivery-scope.json"`。这份文件列出**完整交付的页序**和确定该范围的依据，应在制作前保存。初始化会将这份范围与可更新的方案分开记录，刷新、审查和交付时均会核对。省略 `scope` 时，兼容流程会锁定首次初始化时的页序，因此应先确认当时的输入完整。旧项目可直接进行局部编辑。变更页数或页序前应先绑定交付范围。明确调整范围时，先更新预期页序，再执行 `delivery_scope.py bind --out <build> --file <new-scope.json> --basis "actual change decision"`，保留以往的范围记录。发现意外漏页时，应补齐缺页。

新项目需要逐页方案，用户明确要求省略时可跳过。刷新会核对页序、当前规划文档和图片文件内容，也支持已有旧项目。必要的素材使用事项必须先解决，才能导出。科研结论的准确性仍需依据原始材料核实。

生成大纲时，脚本默认从同目录读取 `style-profile.json`。视觉规范存放在其他位置时，使用 `--profile <file>`。包含 `visual_system` 的配置会检查全稿共用的文字与色彩定义，以及各页所选的页面类型和文字用途。共用规范变更后，应更新受影响页面的配置和 SVG，重新生成大纲、刷新项目并查看最新渲染。 [全稿视觉规范](visual-system.md)

<a name="complete-the-one-page-pilot"></a>

### 完成单页试排

保留完整大纲和全稿清单。选一页单独试排，沿用其固定页面 ID，为它另存逐页方案、制作配置和交付范围。将试排方案的页数和时长设为这一页，将适用要求、素材权限、出处和参考映射一并保留。试排使用的视觉规范沿用全稿设置，只保留适用于该页的 `style_targets`，并把其页码映射为 `1`。全稿视觉规范和输出目录供后续制作使用。

以下预览命令可用 `--out work/pilot` 运行。检查 HTML，在源文件修正问题并重新渲染。登记当前 HTML 的检查结果后，用锁定版本的 PPT Master 导出这页，查看实际 PPTX 的渲染。两种格式均通过检查后，执行 `review_gate.py finalize --out work/pilot`。采用 `reference-detail-v2` 的项目先[登记这份已评分的单页试排](pilot-scoring.md#最终交付核对试排)。只交付 HTML 时，执行 `finalize-preview`。将观察和修改记回全稿大纲和视觉规范，并在完整项目中采用修正后的 SVG。其余页面的源文件准备好后，执行 `build_html.py --spec authoring/deck.json --out work/my-deck`，再检查全稿。

<a name="preview-and-inspect"></a>

## 预览与检查

```sh
node scripts/render_check.cjs --out work/my-deck --playwright-module /path/to/node_modules/playwright --channel msedge
python scripts/review_gate.py pending --out work/my-deck --stage html
```

其他平台可使用本机安装的 Chromium 或适用的 Playwright 浏览器通道。查看 `pending` 列出的页面，为每页记录一项具体的视觉检查结果。单页示例为 `review_gate.py record --out work/my-deck --stage html --pages 1 --observation "The two plot areas start on the same visible edge and both legends are fully visible."`。批量登记时，在逐页检查后写成以页码为键的 UTF-8 JSON 对象。

```json
{
  "1": "The two plot areas start on the same visible edge; both legends are fully visible.",
  "2": "The three stage labels sit above their corresponding arrows and leave a clear gap."
}
```

执行 `python scripts/review_gate.py record --out work/my-deck --stage html --file html-observations.json`。各阶段都会核对页数、页序、逐页源文件或导出结果的指纹，以及截图文件内容。记录缺失、过期，或把同一段观察用于不同截图时，页面仍会标为待检，旧记录也适用这项检查。仅更换页码的通用观察也算复用。应重新检查这些页面，可沿用与当前证据一致的逐页记录。若接受替代字体，须明确登记，报告会记录这项替换。

用户只要求 HTML 预览时，以 `review_gate.py finalize-preview --out work/my-deck` 收尾，报告会标记 `ppt_verified: false`。交付完整 PPTX 则需完成 HTML 和 PPTX 两轮检查。预览语言随视觉规范设置，中文规范会生成中文导航。

采用视觉参考的项目还要对照实际参考稿与代表页，逐项检查视觉规范中的 `style_targets`，然后执行 `python scripts/style_review.py record --out work/my-deck --file style-assessment.json`。指定的对照记录须齐备、通过且对应当前版本，之后才可确认预览或导出 PPTX。 [风格保真检查及记录格式](style-fidelity.md)

新项目采用 `reference-pair-v1`。先执行 `python scripts/style_review.py compare --out work/my-deck --reference private/reference.png --page 1`。参考是缩略图拼版时，可用 `--crop X Y W H` 指定裁切区域。查看生成的对照图和实际页面，记录参考稿特征、调整理由和仍存在的差异。差异有待解决或对照图已过期时，审查暂不通过。对照图供项目审查使用，应作为私有证据保存。

淡雾、投影、图窗边缘等关系需要近看时，用 `compare --regions regions.json` 生成[局部对照](style-fidelity.md#局部对照关键区域)，随后在实际 PPTX 渲染的相应区域复查。

### 记录海报整页局部和字组

明确要求整套以独立艺术海报呈现时，在计划 `brief.presentation_intent` 写 `"poster-series"`。混合类型稿在采用海报设计的页面写 `design.editorial_poster: true`。有实际视觉参考时逐页写 `reference_use`，选主参考或说明无直接对应原页的延伸，并给该页设置可观察的样式目标。这一模式用于文旅、艺术和杂志式海报。科研页沿用原有验收。既有工程继续使用所建版本的记录格式。

用 `review_gate.py record --file` 分别给 HTML 和实际 PPTX 保存三项观察。已有密度协议的页继续加 `density` 字段。每项都须有不同的当前页实际观察及 `passed`、`failed` 或 `pending`；只有三项全部通过才能进入后续步骤。显式失败会留在现有问题清单，需修完并查看新渲染后登记解决。

```json
{
  "1": {
    "observation": "大字和照片在边界处交错，人物与完整题名都能辨认。",
    "poster": {
      "composition": {"status": "passed", "observation": "参考中的人物横跨明暗交界，在横屏里改成头肩跨界，同时维持相邻空区。"},
      "detail": {"status": "passed", "observation": "图窗外的短签定位对象，旁边两行观察解释反光，另外一侧的留白保住轮廓。"},
      "roles": {"status": "passed", "observation": "两个并列题签同级，日期与材质说明可凭不同字形与疏密读成两种信息。"}
    }
  }
}
```

### 记录逐页密度与细节

计划采用 `page-density-v1` 时，HTML 和实际 PPTX 都要逐页看完后再登记。常规观察仍写实际位置或图文关系。`density.observation` 写出看到的主次信息、图文和背景细节，并说明它们如何完成计划。留白例外要回看用户的实际要求或指定参考。失败写 `failed`，尚未确认写 `pending`。改稿后查看当前渲染，只有达到该页要求时才标 `passed`。

```json
{
  "1": {
    "observation": "三个实拍窗口的编号与右侧路线的三个节点一一对应。",
    "density": {
      "status": "passed",
      "observation": "入口全景、展区局部和出口三张图承担不同讲述任务。右侧地图把三个节点连成一条路，图注与路线都可读。"
    }
  }
}
```

这份 JSON 继续用 `review_gate.py record --file` 登记。单页也可同时传入 `--observation` 和 `--density-observation`，用 `--density-status` 记录结论。检查会将结论与当页计划和截图版本绑定。HTML 的密度记录缺失、过期或未通过时先修复再导出。实际 PPTX 也通过后才交付。

<a name="known-failures-survive-a-replacement-assessment"></a>

### 记录问题并复核修复结果

未达成的视觉目标和已登记的差异会自动写入 `review-findings.json`。用户或制作过程中发现的具体视觉问题也要记录。

```sh
python scripts/review_findings.py open --out work/my-deck --stage html --page 2 --origin user --issue "Caption crosses the visible picture edge"
python scripts/review_findings.py resolve --out work/my-deck --id F0001 --observation "Moved the caption below the picture; inspected its clear gap and local alignment in the new render."
```

修改后刷新项目、重新渲染并查看实际页面，确认问题解决后再关闭记录。已被判定不合格的相同截图仍不能通过。截图文件发生变化后，也要查看对应问题是否真正修复。用户明确接受某项有意保留的差异或变更要求时，可在 `resolve` 中使用 `--accepted-basis "actual user decision"` 记录实际决定。HTML 阶段仍有未解决的问题时，导出会被阻止。PPTX 阶段发现问题时，可重新导出验证修复，待问题关闭后再交付。用 `check --out <build>` 核对两个阶段的问题是否全部关闭。问题和修复记录应随项目保留。

<a name="official-conversion-dependency"></a>

## 安装官方转换工具

PPT Master 需单独下载，版本由 `dependency-lock.json` 锁定。

```sh
python scripts/fetch_ppt_master.py --dest vendor/ppt-master
```

阅读 PPT Master 的 `SKILL.md`，运行署名检查，再查看它规定的流程选择方式。此项目的导出脚本通过官方快速转换接口，处理已经制作完成的 SVG 源文件。用户要求直接编辑原生 PPTX 时，使用 PPT Master 官方的原生编辑流程。保留上游声明和检查，并依据当前任务的授权判断是否需要请用户确认。

```sh
python scripts/export_pptx.py --out work/my-deck --ppt-master vendor/ppt-master --pptx work/my-deck/result-v1.pptx
```

导出脚本会拒绝过期的源文件和审查记录，核对转换器是否为锁定版本，运行上游质量检查，并保留中间目录。导出和最终检查都会验证实际 PPTX 文件、逐页制作的文字内容及备注数量。回读文件可发现文字丢失和异常狭小的原生文本框。查看渲染结果时，应与原材料对照，确认标签、单位和结论清楚无误。

### 保留图表数据和表格单元格的编辑性

当用户需要在 PowerPoint 中直接改数据或单元格时，先用真实数据完成包含这类对象的单页试排。按锁定版本 PPT Master 的 `references/native-data-interface.md` 编写与可见 SVG 一致的 JSON 和相应的 `data-pptx-replace-with="chart"` 或 `"table"`。在需要确保原生化的具名分组上添加 `data-ref-to-pptx-native-data="required"`，由此把要求绑定到项目源稿中。新画的 SVG 先同步图形和数据，再运行上游的 `stamp_native_fallbacks.py <svg-file-or-directory> --write`，随后初始化或刷新预览。

标记会在导出时启用 PPT Master 的原生图表与表格转换，并回读此工程内的有效图表和表格标记。已有有效标记需要一次启用时，也可给 `export_pptx.py` 加 `--native-charts-and-tables`。当前数据回读覆盖标准柱形、条形、折线、面积、饼、圆环和雷达图。表格按上游 `ppt-master.semantic-table.v2` 格式填写。用 `pptx-report.json` 和最终交付报告查看通过核验的对象。对图表核对类型、类别、系列及嵌入数据，对表格核对实际单元格。

在目标软件打开试排，检查改一项数据或一个单元格后是否出现预期变化，再对照 HTML 核对布局和单位。只有图片形式的科学原图时，保留来源和内容，按用户授权处理。在交付里说明图表、形状和照片各自可执行的编辑。

<a name="font-saving-reminder-at-delivery"></a>

### 交付时提醒嵌入字体

交付已验证的可编辑 PPTX，并列出实际使用的特殊字体。每次交付时附一条简短的嵌入提醒。收件人可在桌面版 PowerPoint 中嵌入已安装且授权允许嵌入的字体。这一步可由收件人在收到文件后完成。在 Windows 版 PowerPoint 中打开 **文件 → 选项 → 保存 → 在文件中嵌入字体**（**File → Options → Save → Embed fonts in the file**）。如果后续还要编辑，选择 **嵌入所有字符**（**Embed all characters**），再保存 PPTX。 [Microsoft 字体嵌入说明](https://support.microsoft.com/zh-cn/office/fonts/benefits-of-embedding-custom-fonts)

<a name="score-a-reference-pilot-on-the-delivered-render"></a>

### 用实际导出结果给参考试排评分

试排需要按参考稿评估风格保真度时，将已确定的评分表和独立审查记录随构建产物保存。HTML 通过检查后，导出单页 PPTX，用实际 PPTX 渲染器生成截图，然后执行以下命令。

```sh
python scripts/check_pilot_scores.py check --rubric pilot-rubric.json --review pilot-review.json
```

命令返回非零退出码时，回到造成试排失败的源文件修正。评分通过后，还要完成当前 HTML、PPTX 和问题记录的各项检查。扩展到全稿前，将通过审查的观察记入完整大纲和视觉规范。 [审查交接与评分格式](pilot-scoring.md)

<a name="verify-the-actual-pptx"></a>

## 检查实际导出的 PPTX

当前环境提供 Artifact Tool 模块时，可执行以下命令。

```sh
node scripts/render_pptx.mjs --out work/my-deck --artifact-module /path/to/@oai/artifact-tool/dist/artifact_tool.mjs
python scripts/review_gate.py pending --out work/my-deck --stage ppt
python scripts/review_gate.py record --out work/my-deck --stage ppt --file ppt-observations.json
python scripts/review_gate.py finalize --out work/my-deck
```

Artifact Tool 模块由当前环境提供，可用时传入它的实际路径。否则，可从 PowerPoint 或其他可用的 PPTX 渲染器导出每页 PNG，再用 `record_external_render.py` 登记。脚本会对实际 PPTX 和各页截图计算哈希，将它们与审查记录对应起来。检查 PPTX 时应使用它的实际截图，并在交付前确认所用渲染器可用。

可用环境变量 `PPT_FONT_DIRS` 指定额外的字体目录，多个目录使用当前系统的路径分隔符。检查会记录稳定的系统或用户字体目录，供后续复现。

HTML 和 PPTX 都可以用 `--pages 3 --observation "…"` 登记单页，或用 `--file` 传入逐页观察。各制作深度均使用同样的渲染和源文件检查。源文件的固定画布决定构图和宽高比，预览的缩放倍数决定显示大小。查看实际 PPTX 时，检查字体映射、换行和裁切，尤其留意同一个 SVG 在原生渲染中的表现。

<a name="native-editable-picture-crops"></a>

## 保留可编辑的原生图片裁切

制作嵌套图片裁切时，使用归一化的 `viewBox`，其中仅包含一个内层图片，设为 `x=0 y=0 width=1 height=1`，并指定 `preserveAspectRatio=none`。登记素材出处后，内层图片保持匿名。外层容器只用规范支持的裁切属性。在其外侧的表现分组上标记明确的背景角色和单图透明度。已有像素坐标裁切可通过 `python scripts/normalize_picture_crops.py <build>/project/svg_output` 转换，同时保留可见的图框。随后刷新 HTML 并检查。超出原图范围的裁切会被拒绝。应在批准视觉效果前完成这项检查。

初始化时，匿名内层图片使用最近的具名外层容器登记素材出处。遇到像素坐标的裁切路径，脚本会拒绝转换该文件。先把裁切路径和图片改用同一套归一化坐标，再继续处理。已经归一化的裁切路径会保留。

对于不规则的带形照片裁切，使用锁定版本 PPT Master 中仅作用于图像的 `clipPath` 规范。一个局部路径或多边形即可生成原生自定义图片形状。注意半透明的盖层可能露出原图的矩形接缝。按上游文档 `references/shared-standards-core.md` 第 1.2 节制作，并检查实际导出的 PPTX。

<a name="irregular-picture-geometry-in-office-renderers"></a>

### 在 Office 渲染器中检查不规则图片形状

自定义图片形状在浏览器中的裁切和在 Office 中的图片填充可能有差异，即使轮廓吻合也要查看照片内容。一次 WPS 12.0 检查中，铺满全页的原图裁为较窄的带状区域后，轮廓得以保留，但照片被压缩到这段轮廓的范围内。对照实际 PPTX 渲染才发现这个问题。

当裁切区域只占原图的一部分时，让图片外框贴合可见范围。

1. 计算曲线的**真实极值**。对于贝塞尔曲线，需同时考虑曲线内部的极值点。
2. 用极值确定的矩形作为外层嵌套 SVG 的 `x`、`y`、`width` 和 `height`，在归一化 `viewBox` 中保留它对应的原图区域。
3. 在外层容器上加 `data-pptx-crop="1"` 和 `overflow="hidden"`。将裁切路径用在唯一的匿名内层图片上，并设置 `x=0 y=0 width=1 height=1` 及 `preserveAspectRatio=none`。
4. 让裁切路径与原图使用同一套归一化坐标。避免按裁切后的图框再次归一化路径。具有语义的背景角色写在外侧的表现分组上。
5. 在 HTML 和实际 PPTX 中找同一个容易识别的对象，比较其宽、高和相对于图框的位置。轮廓相同后，还要核实照片内容有无被拉伸或移位。

按锁定版本的文档使用裁切功能，可保留可编辑的原生图片形状、裁切范围和原图比例。沿用已通过完整性校验的转换器实现，并保留幻灯片的可编辑文本。换用其他渲染器版本时，应重新核对效果。
