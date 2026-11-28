# Typography in relation to images

Use this when letters, pictures or their background affect what an audience can read or do. This includes quiet graphs, projected lessons, editorial photography and product reveals.

## Extract the reference's decisions

Use the actual slide at reading size and a crop of the critical letters when necessary. On each studied page record an identifiable phrase or label for each active text role. Shared roles may point to an earlier thorough observation; record exceptions and what changes between the title, body and evidence pages.

| Question | What to record from the reference |
|---|---|
| **Which face is it, and how do you know?** | In editable PPTX, trace the actual text runs and any paragraph, placeholder, layout, master or theme style they depend on. Use `inspect_reference.py` to locate explicit per-run Latin, East Asian, complex-script and symbol fonts, defaults and the associated master's theme fonts. Check the rendered glyphs for fallback or artificial bold. In a text-based PDF, check the reported font name against the rendered spans. With only pixels or outlines, describe visible letterforms and confidence. Use stroke contrast, serif or brush endings, proportions, width, counters and numeral shapes to explain any match. Record custom lettering or text embedded in an image when identifiable. |
| **How many families and styles are visible, and where?** | Map actual text to roles such as main title, subtitle, chapter number, leading sentence, body, unit, graph label, footnote, caption and marginal note. Count distinct confirmed families, styles or weights within each family, and visual text levels separately. For a mixed line, mark the actual Chinese, Latin, numeral, symbol or accented segment and how its height, weight and baseline relate to the rest. Unconfirmed faces remain described by their visible traits. |
| **How is each group set?** | Record size or visible size ratio, face or width class, weight, italic or rotation, ink color or gradient, contrast on the local ground, tracking, leading, line count, wraps, alignment and paragraph spacing. In a screenshot, estimate relative sizes from the glyphs. Locate shadow, outline or gradient inside the lettering separately from any treatment behind it. |
| **Where does it sit?** | Give approximate x/y and span, then anchor the visible ink to a margin, baseline, image edge, architectural line, blank area or nearby label. Separate the frame from the visible strokes. Record intentional off-axis placement, overlap or crossing, what can occlude what, where a line breaks against a picture, and which boundary must stay clear. |
| **Why do the pairing and placement work?** | Trace which words the viewer reads first, what quieter type does, and how contrast in width, stroke and ink mass balances the picture and negative space. Identify the function of a recurring baseline, a broken alignment, or a deliberate overlap. Locate the least legible word and say what changes if the secondary face or placement is removed or swapped. Make the explanation specific enough that another person can inspect it, for example “a narrow, warm cursive line brushes the top of the heavy pale title, preserving its lower letterforms and leading the eye toward the subject.” |

Use the evidence to distinguish deck-wide decisions from one-page display treatments. The same weight and visual edge can connect chapters whose headings are in different positions. An extra face may establish a distinct reading or compositional role. Record the role and useful contrast when deciding whether the new page should keep it, adapt it or omit it. Typeface choice alone does not establish fidelity; reproduce the intended relationship using available, permitted fonts and the new text.

Editable sources expose declarations and inheritance clues. Inspect the source and target renders to confirm effective faces, spacing and breaks. PDF names may describe embedded subsets and an outlined title may have no text metadata. Record what was verified, estimated, or left unresolved. Compose the new words and lettering for the actual content.

## Decide what the letters do

Choose the jobs present on this page. Use the actual string, including its longest label or smallest meaningful sign, to make the decision.

| What the audience needs | Type and placement decision | Check in the rendered page |
|---|---|---|
| Find a claim, then its evidence | Reserve a repeatable weight or ink color for emphasis. Place the condition or unit next to the value or panel it qualifies. | Point to the evidence, then read its condition and unit without searching another column. |
| Compare values or distinguish symbols | For a numeric table, align decimals or use tabular digits where useful. For a standalone figure, optically pair the numeral and its unit. Check mixed-script baselines, minus signs, degree marks and subscripts in the chosen face. | Change the shortest value to the longest supplied one. Compare the same quantity down the column and check that a missing glyph or line break cannot change its meaning. |
| Locate an object or guide attention | Give the caption an unambiguous visual anchor such as the joint in a photograph. A repeated label can signal a sequence or a speaker change. | Read one caption, then point to its exact subject. If a neighboring part is equally plausible, move the label or add a short leader. |
| Set a voice, balance a silhouette or create depth | Choose letterforms for their visible width, stroke contrast and ink mass. Anchor a compact text block to a quiet shadow, or place recognizable strokes of a title behind a contour. | Look at the real text with the new crop. Both title and silhouette should read, and the small copy should have a purpose at its intended viewing distance. |
| Pace a demonstration or ask the viewer to act | Give the prompt a distinct position and a readable action verb. Carry the same variable labels into the worked example. Reveal the answer at the planned teaching beat. | View the prompt alone, then the explanation. A learner can tell what to do before seeing the answer and can find the same variable afterward. |

Choose a family for the relevant distinction. Compare Chinese headings at their actual weight, mixed Chinese/Latin strings at their rendered baseline and length, and projection text against the least legible part of the picture. Treat scale, ink weight and contrast as separate controls. A very large pale chapter number can support the composition while a smaller high-contrast name gives the actual chapter. Where a color carries a required meaning, reinforce it with wording, position or shape.

## Choose a repertoire, not a fixed font count

There is no universal one-font or two-font limit. The reference and page job determine the number. A scientific evidence page may need a restrained set; an editorial or cultural page may need several contrasting families. Conversely, do not add fonts just because an expressive reference exists. Each additional family needs a distinct communicative or compositional role.

Define the deck's available type roles and allow each page to select the subset it needs. Consistency means that recurring roles and contrasts remain recognizable, not that every page uses the same number of families or identical title placement. Record deliberate page-specific variations in the style profile. For synthesis from multiple references, choose a coherent new repertoire rather than collecting every source's font treatment.

Small text can establish rhythm and reward close reading. Give it real content and set its size and contrast for the intended viewing mode. Core claims and essential evidence remain legible in presentation view. Use the checks below when the reference or the design uses small type as a visible layer.

For expressive pages, plan **text blocks**, not isolated font sizes. Give each block a reading job, a visual anchor, approximate width/line count, and its weight relative to the subject and neighboring blocks. Check compact versus dispersed text, short versus long lines, the area occupied by the block, and how much quiet space it leaves. A title made enormous while every other block has similar weight is not automatically a hierarchy. Conversely, a reference using only a large title and a compact paragraph does not require extra size tiers. Avoid spreading optional metadata down a full-height sidebar merely because space is available; a close-reading caption may belong in one quiet cluster.

Analyze what the reference's small copy does as writing: scene-setting, a sequence of observations, explanation, evidence or identification. Write new content with that function and concrete ties to visible material. A lyrical paragraph and a museum label are different reading jobs. Do not substitute generic mood phrases for the reference's narrative, or borrow its wording or factual setting to manufacture a similar look.

For a poster study, use the actual written lines as part of the composition. Test a short brush phrase against a longer serif line, vary the inset against a real curtain edge or shoulder, and use a quieter face or weight for a credit. Match the ink shapes and widths to the available space. A short line can sit farther from the edge when it balances a dense image. A change in type family must change the rhythm, voice or legibility. Record the main groups and the measured effect in `type_system` and `failure_checks`.

For an information spread, write the claim and identify its main figure before setting type. Separate the reading tiers through scale, weight, spacing, or grouping. If a title, finding, figure label and explanation all look like body text from presentation distance, revise the hierarchy. Keep directly comparable evidence at comparable scale and keep the units and conditions possible to read.

## Compose with the photograph

Use the visible subject, light, direction and negative space to place type. Choose a crop that supports both the photograph and the words. Horizontal/vertical contrast, large/small contrast and serif/sans contrast are separate tools; do not apply all of them mechanically to every page. Chinese vertical writing needs intentional punctuation and column order; stacking characters is suitable for short display labels, not a substitute for proper long-form vertical typesetting.

Shared-edge alignment is a default for comparable peer modules, not a ban on editorial composition. Declare intentional offsets, inset labels or image/type overlaps with a local reason and appropriate bounds. Maintain ordinary alignment checks elsewhere. Never increase a global tolerance or waive all overlaps to excuse a poorly placed element.

## Select usable, licensed fonts

### 科研稿统一，文旅艺术稿逐页变化

**科研稿统一。** 在最难读的结果页试用真实图表、单位、长标签和中英混排，定好全稿字级。同级标题、正文、图注、图例、轴标签、数字与单位分别统一字体、字重、字号、行距和对齐。逐页核对可读性与一致性。共同字级出现问题时，先调整规范并同步同类页。构图可以随证据变化。

**文旅、艺术和编辑型稿逐页变化。** 每页从各自的题材、真实文案和参考构图出发，主动重新设计标题和小字，包括展签、日期、边注和数字的字形、比例、方向、组合与落位。画面或参考关系变化时，选取能体现差异的字体或编排。合适的部分可以保留，其余重找、重排。路线图、活动日程和同口径数据的可比标签可按阅读需要统一。用项目色、图像处理或标识串起整套。

**有衬线与无衬线的试排建议。** 科研页的标题和小字可以优先试无衬线体，用真实图表、长标签、数字和单位确认阅读速度。文旅、艺术和编辑型展示页按[有衬线优先规则](#展示页的有衬线优先试排)试排标题、副题和释文。其他角色根据题材、参考、实际文字和观看距离选择。需要快速定位的地点、时间或路线，可把实际阅读效果作为选字依据。

每页用实际版面复核。科研页的记录核对同类角色是否一致且读得清。文旅艺术页的记录写清哪些部分为它做了变化，哪些沿用、为何合适。用户指定字体、品牌规范或固定版式时，按实际要求试排并记录依据。

### 同级成组，按阅读职责变化

排版前先找出并列小题、同类图签、同级建议等可比较组。作用相同的字组用能让人识别为同级的字体、字重和其他关键规格。位置、行长或墨色可随字数、底色和画面调整。说明、索引、日期、边注等承担不同职责的组，在艺术页主动试不同字形和编排。若整页看起来只有同一种字体声调，回到参考和真实文案，比较有无衬线、字面、间距及墨色在当页的效果。若变化把并列项排出高低级、造型与画面气质脱节，收回对应变化。选择具体字体与变化幅度以画面为准。科研页延续全稿的共用分工和规格。

需要机械复核同级格式时，在 `slides[].type_peers` 记录可比较的原生文字组。每组写 `role`、至少两个源 SVG 文字元素的稳定 `ids`，以及本组实际需要对齐的 `match` 属性（从 `family`、`size`、`weight`、`tracking`、`style` 选用）。构图、墨色、对齐边和内容不同时仍可成组。程序校验所声明的格式关系，人工查看组内节奏和组间区别在画面中是否成立。

1. **先为尚未确定的角色找字。** 依据需要的笔画、宽窄、字面、重心和辨识度查找。开放的角色至少对照两种有实际差异的候选，其中至少一种来自 [100font](https://www.100font.com/) 或作者、铸字厂等许可来源。在本机已有候选时也完成这一步。科研稿集中试好共用角色。文旅艺术页先判断本页要变的部分，再为这些角色重新找字。标题可能要比较细高反差的衬线和连笔手写。正文可能要比较同一行宽下不同字面的字密度。数字可能要比较投影尺寸下的小数点和中英对齐。
2. **拿实际字句上版。** 用同一张图、文字、版面位置和显示尺度保存对照。记录哪种字形符合当前角色，哪种挤压画面、改坏换行或削弱信息层级。检查生僻字、繁简、标点、英文、数字、单位和图例。可以先下载经过核实的候选 `.otf` 或 `.ttf`，用本地 `@font-face` 对照；私有稿件在本地试排。已通过对照的方案在其他页仍逐页检查，发现任何角色不适配时为该角色重找、重试。
3. **取得选中的字体。** 从作者或官方发布页核对使用、嵌入、改作及分发条件，保存实际文件与许可。Office 优先试匹配的静态字体，按授权使用正常的用户级安装方式并重开应用。记录实际字体族、字重或样式、版本、来源、许可及影响的对象。发生缺字时换候选，装不了字体时先比可用的交付路径；每一种保留的方案都达到本页视觉或阅读要求。
4. **需要时把短字组做成透明 PNG。** 可用字体仍达不到必要的字形、轮廓或叠放效果，且允许作图时，单独绘制或生成承担造型作用的短字组，也可将许可允许的本地试排做成透明绘字。输出有真实透明通道的高分辨率 PNG，作为独立图层参加构图。逐字核对原文、透明边缘、裁切与叠放顺序，保留原文和来源。正文、数据、公式、单位及必要说明继续用可编辑文字。用户要求对应字组可编辑时，选择能通过画面验收的原生字体方案。确因访问、授权或可编辑性限制只能从本机候选中选择时，记录实际搜索与限制，并留下能证明当前画面成立的试排。

### 用实样决定标题的实现方式

先判断普通活字、局部混排或定制字形哪种能承接原图。原图靠特定笔画、回锋或相邻字的轮廓留出空间时，用当前标题和实际要进入的小字一起试，核对开口、最窄净距、进出方向和保留的识别笔画。现成字体和局部排版做不出决定视觉效果的字形时，按许可制作独立透明标题图层。逐字对照文案，再核边缘、关键笔画和入版后的前后顺序。对照实际 HTML 和 PPTX，由可见效果决定方案。普通正文、数字、图表和用户明确指定要编辑的对象按其要求保留原生结构。

### 在现有大纲记录试排与逐页结论

采用 `visual_system` 的新稿在计划顶层写 `font_trials`，以候选方案 ID 为键。用不同 ID 保存同一角色在不同页面的不同选择。每个方案有 `sample`（真实试排字串）、`effect`（文字任务及目标效果）、`decision`（选择理由）和 `mode`。

| 模式 | 补充记录 |
| --- | --- |
| `compared` | `family` 为实际选定的字体族。至少两个不同家族的 `candidates` 分别含 `family`、`source`、`observation`，至少一个 `source` 为可核对的公开发布来源。 |
| `specified` | `family` 及 `basis` 指明用户要求、品牌规范或需保持的原版依据。仍检查真实文字。 |
| `limited` | `family`、实际试过的 `candidates`，以及 `basis`（具体限制）和 `search`（已经尝试的路径及结果）。 |
| `lettering` | 曾试过的 `candidates` 及字体方案达不到的效果。若无法获得公开候选，在 `search` 记录实际尝试及原因。 |

除 `specified` 外，`board` 指向计划目录内的本地 PNG/JPEG 对照图，`board_sha256` 对应该次试排。可以在一张有清楚分组的对照图展示多个方案。逐页在 `slides[].font_review` 以实际采用的方案 ID 记录 `sample`（当前页文字）、`decision`（`choose` 或 `retain`）和 `observation`（本页具体理由）。`retain` 也要核对当前图文后的真实结果。

在实际 SVG 的 `<text>` 或语义分组上写 `data-ref-font-trial="方案ID"`，字体声明的首选族使用相应的选定族。单独设置字体的混排 `<tspan>` 使用对应的方案 ID。同一行用到多个东亚字体时，按字体分为独立的 `<text>`，分别标注 [PowerPoint 东亚字体](style-schema.md#custom-east-asian-display-fonts)。艺术字独立用 `<image>`，写同一属性与逐字准确的 `aria-label`，并在页面素材记录里保留原文及来源。普通照片沿用现有素材流程。文件检查用实际 SVG 匹配方案、每页文字和角色。字形是否逐字生效、图文效果及原生图表中的字体在渲染页复核。

Keep text editable where the converter supports it. Inspect the real PPT render for fallback, synthetic weights, line reflow, vertical placement and lost tracking. If the export cannot express a key treatment, revise that treatment or use a supported representation and document the consequence; do not silently deliver flattened body text.

Check the exported text runs' actual Latin and East Asian typefaces as well as the rendered page. For a selected custom CJK face, [declare the East Asian face on the SVG title](style-schema.md#custom-east-asian-display-fonts) to preserve it through the editable export. Verify the HTML font report, `pptx-report.json` and the actual PPTX render. Check each important display phrase for partial fallback even when the browser names the expected family on that line.

For a newly introduced family/weight or uncertain conversion, settle this in the pilot: use the actual title and a short mixed Chinese/Latin/numeral/punctuation sample, inspect the browser's resolved face where available, then render the exported sample in the target application. A CSS weight number and a font menu label may resolve to different physical faces. Theme aliases in PPTX also require resolving the effective East Asian font. Record the chosen mapping once and keep the active outline consistent with it. Reuse a verified mapping in unchanged conditions; do not repeat this investigation for every routine edit.

Identify special faces that the recipient may lack and keep their text editable. At PPTX handoff, name the special faces actually used and include the [PowerPoint font-saving reminder](runtime.md#font-saving-reminder-at-delivery). Where a font's license allows editable embedding, the desktop application's all-characters option supports inserting new text in that font later.

## 小字的字体编排和近读验收

<a name="艺术类非信息页的小字字体默认"></a>

### 展示页的有衬线优先试排

文旅、艺术和编辑型展示页，在主标题、副题、释文和说明性小字中优先比较有衬线方案。中文可先看宋体及明朝体一类的字面、横竖反差和收笔，西文按展示或持续阅读试选。原图明确的字形分工、品牌、资料速读及用户指定字体按各自的作用定稿。原图同级反复使用一个规格的地方保留一致。实际采用的字体家族、字重、字幅和各自的工作分别记录。

用真实文案、对应底图和同一显示尺度试字。按可见字面核对混排的字距、基线和行间净空，日期连同年份、范围符和小星期一起试。旋转、倾斜和拉伸单独记录其作用和参考依据。参考靠多个不同字形建立分工时，用真实字体或有同等作用的字形来实现。

**先看原稿上的小字怎么成组。** 从对应海报或页面指出图注、时间地点、材料边注、版边信息等实际存在的角色。观察哪些组贴着图窗、进入色块或随主体边缘转折，哪些组围绕画面形成疏密。记下字号差、黑度、行宽、方向和换行方式。在横屏重构后，用真实新文案承接这些阅读关系，并在当页字体记录里写明保留或调整的理由。

### 先在大纲写出小字文案

文旅、艺术和杂志式页面优先准备多组内容各异的小字，并在逐页大纲写出**实际要上屏的字句**。每组记录它写什么、提供什么新信息、贴哪处画面、预计排几行及读者先看哪一组。先按实际内容写成有长有短的字组，再试字宽、起线和留白。长短与疏密由原参考、本页任务和图文关系决定。需要更多细节时，从底稿找场景、材料、观察或局部说明来补足。

例如一页可以同时有图边的极短物件名、错落的一行地点与日期、两三行材质观察，以及页角更轻的图组索引。短签给对象命名，较长边注解释观众能看到的特征，索引引到另一处细节。各组真实字句分开写进 `content`，在 `type_system` 或当页排版方案记录预期行宽、组内断行、对齐与画面锚点。试排前读一遍每组文案，检查相邻块是否有长短和内容差异；参考需要这种节奏而大纲仍是等长短句时，先修文案及分组。科研页的可比图签、数值和单位沿用统一写法与排法。

**再按位置与用途选字。** 用这一页的实际文案试排每组小字。科研图注、单位和标签沿用全稿统一规范，让读者跨页定位和比较。文旅艺术页先看本页内容、参考和每组小字的位置，再选择适合的变化。并列展签可以统一，同页的日期、边注和图签可以各有字形与排法。

| 检查项 | 用实样决定什么 |
| --- | --- |
| 字体与字形 | 比较有衬线与无衬线的语气、笔画粗细对比、字面宽窄和字腔开合。边栏可试窄体，短注可试轻衬线，数据可试等宽数字。比较中西文字高、基线和数字形状。细字放进浅底和深底实际试读。 |
| 字重、字号与墨量 | 对比字在画面上实际占多少墨色。小字号可以用更稳的字重；用大小、浓淡、普通体与斜体区分名称、说明和次要信息。检查反白后细笔画是否还清楚。 |
| 间距、行款与方向 | 短签试松紧字距，段落试行距、行宽与断行，成组日期可试按数字对齐。根据图窗与边界选择左齐、右齐、沿线或竖排，保留组内关系与组间间隔。 |
| 颜色与底图 | 按位置试墨色、强调色、反白和局部对比。小字可呼应主图取色或拉开阅读层次。重要日期、数据和解释在预定观看距离应能读清。 |
| 与图形的关系 | 图签贴住或指向对象，边注借色界落位，日期可用独立行块。细线、括号、底色、图窗和索引可以增添层次，每项都对应实际文字或信息。 |

**用小字平衡画面。** 先找主体的视觉重量和有意留白的位置。判断哪个空区适合用真实信息承接视线、平衡一侧的重图或建立近读层，哪个空区承担停顿或保持主体轮廓。例如主图在右侧很重时，可以把简短地点说明压在左下的浅底，用较深但克制的墨色稳住下缘；窄图边用贴边展签串起图窗，顶部留出足够空间让大字呼吸。用同一构图比较有无该字组的效果，确认它的位置、范围、密度和颜色确实改善了节奏。文案来自真实物件、地点、材料或观察。

**在整页和局部分别判定。** 整页远看核对次级字组的方向、密度和轻重，近看确认能读出文案并辨认它归属的对象。参考有多组错落小字时，在相近显示尺度裁出对应区域，核对新页如何承接各组的阅读关系。连续几页使用相同小字方案时，逐页确认该方案仍服务于本页内容。统一排法适合有意成组或需要比较的文字。若套用的排法抹掉参考中影响阅读的层次、字体与本页文字不合、或图注失去图像锚点，就重做相应部分。用可上屏的真实内容补足说明，并保留参考有意留下的空白和读字净区。

沿用 `type_system` 或当页排版方案记录小字的角色、实际文案、选中的字体与排法、所贴的图像或边界，以及它平衡哪块空区或衔接哪组图文。用 HTML 和 PPTX 的整页看视觉重量与留白，用同一区域近看变细、换行、裁切、对比和字图衔接。独立记录小字结论。若主要小字组没有层级，落位打破有意留白，或几个不同位置全套同样处理造成阅读和画面失衡，退回相应部分，即使大标题与整体画面已达标。

When a poster reference relies on visible material in a quiet area, note where the texture, broad light falloff and contact shadow are visible. Choose clear areas without text and the subject edge as comparison points. View equal-sized reference, HTML and actual PPTX crops or thumbnails without zooming in, then inspect the weakest letter contrast at viewing size. This checks whether the material actually contributes to the composition. Match the reference's degree of detail and the page's reading job.

## Display numerals and gradient lettering

Align large numerals, units and the line beneath them by their visible strokes. A leading 1, a degree sign and a small currency symbol have different side bearings. Look at the real headline on its photograph at presentation size. If a text frame reports overlap while the glyphs are clearly separated, record the two affected objects and the observed clearance for that pair. Recheck the affected pair after a font or wording change, including the actual PPT render.

When the reference uses a gradient **inside the letters**, note its direction, where the highlight falls across the word and whether the weakest-contrast stop stays legible on the final background. Try the actual word in the pilot. If editability matters, verify both that the text can be selected and that the editable text itself carries the fill. When inspecting a PPT Master export, look for the effective DrawingML text fill (`a:gradFill` on the run or its inherited text properties). A gradient on the surrounding shape or a flattened picture can look identical in a thumbnail. Confirm the result in the target presentation app.

## Background and lighting carry style too

Consider tinted glass when the reference calls for that material, or when the layout needs a clear reading area. First compare the whole page with text on the actual crop, using [image selection and treatment](image-selection.md). If the effect earns its place, choose its position from the line it supports or the image edge it connects. Plan the background showing through it, the direction and width of a highlight, and the layers behind and in front. A native transparent or gradient overlay can give a smoked-glass appearance. Frosted glass also needs real visual softening behind it. Inspect the result in context and at the weakest text contrast. If a panel breaks the composition when viewed as a whole, adjust its boundary, intensity or position. Preserve protected scientific images.

Identify the surface carrying the effect before adjusting it:

- A scientific color ramp can encode a measured value. Preserve the source mapping, legend and units. A decorative ramp on an adjacent header can compete with that scale. Set the header in solid ink if it makes the legend easier to read.
- A backdrop behind projected words can separate strokes from a busy photograph. Check the weakest part of the actual phrase. Try a quieter crop or move the phrase before darkening the image. Any local tonal adjustment needs the relevant image-edit permission. Keep protected figures intact and place text outside them when needed.
- Paper, stone and other artistic grounds can carry depth. Establish the large light and dark areas at thumbnail size, then inspect texture, quiet text regions and the foreground's contact or occlusion at presentation size. A darker silhouette and a finer grain solve different problems.
- A stage render may use one edge highlight to describe a dark product. If the reference echoes a metal reflection in a word, check the direction and hue against the product and test the faintest letter. Keep a technical table or a small caption legible in solid type when it serves a different role.
- A shadow can join an object to its surface, separate two overlapping paper layers, or belong to a photographed scene. Check the contact edge, direction and softness against other objects in the same scene. A cutout or flat diagram may call for no cast shadow at all.

When the reference relies on material or atmospheric depth, analyze its background as a composition: texture scale and contrast, pigment/tonal layers, light direction, soft shadows, edge transitions and quiet reading areas. Separate effects inside the slide from the border or drop shadow used only to display the portfolio image. A flat color plus a generic paper texture may lose the reference's defining depth.

Within the user's creative-image permission, independently generated textures, lighting environments or separate light/shadow assets may support the page. Choose them in the page design outline, harmonize their direction and color with the foreground photograph, and keep typography and necessary foreground objects separately editable. Inspect the whole composition for pasted-on subjects, implausible shadows, busy grain and lost contrast. This is optional art direction, not a requirement to add dramatic lighting to every deck. Do not relight or invent features in protected evidence; a creative environment for a real object must not be represented as its photographed setting. Record the actual treatment outside the slide.

## Inspect the result

Review the cover and the hardest mixed-type/image page at presentation scale and close-up. Check font role continuity, subject clearance, small-text contrast, crop/caption correspondence and optical spacing. Judge a poster's overall balance by looking at its type, image, light and negative space together. On an information page, verify the intended reading order by locating the main claim, evidence and details. A geometric pass establishes only the measurable layout.

Suggested optional profile fields: `type_relationships` (role, page family, placement, image anchor, purpose), `page_type_variations` (page, roles used, reason), `font_sources` (actual family/style, official source, license, local file), and `substitutions` (reference observation, chosen match, visual consequence). These are design records, not slide copy.
