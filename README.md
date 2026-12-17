# TVC Director 3.1 · AI 商业广告导演

在 Codex 里用中文策划一支广告，或只解决眼前的一个问题，例如给同一只香水瓶试三种极繁风格、设计两个镜头之间的转场，或检查成片中的产品变形。

[快速试用](#快速试用) · [安装](#安装) · [56 种视觉方向](references/atlas.md) · [镜头样例](references/forms.md) · [完整流程](SKILL.md)

## 快速试用

已经安装时，在 Codex 对话中输入 `$tvc-director`，接着写你的要求。下面的例子不需要额外素材，也不请求生成图片。

> $tvc-director 为一支透明方瓶香水做 15 秒竖屏广告。先只做视觉提案，用同一机位比较古典花卉、巴洛克和波普三种极繁美学。每种给一个可打开的作品链接、三色配色、布光和产品保护区。推荐一种并设计两个连续镜头，写明导演拍法、切点和备用剪法。只输出文字。

看完后，可以用一句话锁定方向并调整镜头。

> 选 E02 巴洛克。保留孔雀蓝和金色，减少装饰，瓶身标签不能被遮挡。先写 6 镜分镜表，按 24 fps 核对总计 360 帧，等我确认后再画。

例如，第二镜可以沿中轴推向香水瓶，停在金色圆环上。第三镜从同位置、同直径的圆形瓶盖俯拍开始。在两圆对齐的地方硬切，观众会把舞台和产品联系起来。这就是 [T01 图形匹配](references/cuts.md) 的用法。

## 安装

在另一台电脑上使用时，需要能访问本仓库的 GitHub 账号。选一种方式即可。已有同名目录时先核对版本，保留本地改动。

**下载 ZIP**　从仓库的 Code 菜单下载 ZIP，解压后将直接包含 `SKILL.md` 的文件夹改名为 `tvc-director`。复制到 Codex 的个人技能目录。默认路径为 `~/.codex/skills/tvc-director/`。若自定义了 `CODEX_HOME`，使用该目录下的 `skills/tvc-director/`。

**使用 Git**　在已配置 GitHub 访问权限的 macOS 或 Linux 终端中运行以下命令。

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/zhangjiayue651-prog/video-director.git "${CODEX_HOME:-$HOME/.codex}/skills/tvc-director"
```

打开新对话，输入 `$tvc-director` 试用。若未出现，检查有无多套一层目录，确认 `SKILL.md` 与 `references/`、`agents/`、`scripts/` 同级，然后重启 Codex。只复制主文件会缺少参考库。

## 按手头素材开始

| 已有材料 | 可直接复制的请求 |
|---|---|
| 产品图与卖点 | $tvc-director 根据上传的产品图和卖点做 30 秒横屏广告。先整理简报，标出哪些功能还需要我确认。 |
| 参考影片 | $tvc-director 按时码拆解这支片的布光、摄影机运动和声音切点，把观察和推测分开。 |
| 已批准的剧本 | $tvc-director 按剧本给镜头编号，列出缺少的资产。先画 S01 单张黑白铅笔分镜。 |
| 两张正式关键帧 | $tvc-director 写 5 秒首尾帧视频提示词，标清运镜、动作、收势和失败时的剪辑方案。不提交生成。 |
| 成片 | $tvc-director 按时码检查产品外形、光线和动作衔接，只列需要返工的镜头。 |

## 两种模式

- **模式 1 · 全流程**　每步执行前确认。前四步分别提供 A、B、C 三个方案，选定后展开。后六步逐步确认执行计划，关键帧按需制作。
- **模式 2 · 从指定步骤开始**　可以只做一步，也可以指定从哪一步继续到交付。

> $tvc-director 模式 1，为我的香水制作 30 秒广告，从需求分析开始。

> $tvc-director 模式 2，从第 6 步开始，只画黑白分镜，附剧情和俯视运镜图。

参阅[执行规则](references/standard.md)和[八模块提示词模板](references/prompt.md)。方案选择与付费授权分开记录。

## 选风格与拍法

下载 [交互式视觉索引](TVC-Visual-Atlas.html) 后用浏览器打开，可搜索并同时对比最多三项。色板是试拍建议。作品名链接到外部图文页，联网查看，图片使用权需另行核实。

| 参考库 | 选择示例 |
|---|---|
| [56 种美学](references/atlas.md) · [定调卡](references/look.md) | E02 巴洛克极繁 |
| [8 组导演方法](references/camera.md) · [20 种运镜](references/moves.md) | M01 正面调度，P02 直轨推近 |
| [14 种转场](references/cuts.md) · [10 类特效](references/fx.md) | T01 图形匹配，F06 光影 |
| [创意与声音](references/creative.md) · [视觉制作](references/production.md) | 产品保真、角色、白模、Blender |
| [工具适配](references/tools.md) · [审片与交付](references/review.md) | 分段提示词、局部返工、成片检查 |

## 工具与费用

文字策划和提示词可独立使用。实际出图、生成视频、配音或导出需要当前环境有对应工具、素材权限和可用额度。仓库不附带模型、账号或生成额度。需要控制成本时，先说“只做方案和预算，不调用生成服务”。

[项目记录说明](references/project.md) 提供可选的 Python 3.9+ 脚本和示例 JSON，支持检查帧数、分段、依赖和预算。项目记录和客户素材请保存在单独的项目目录中。
