# 山海造境 · Shanhai Forge

**一个给 Codex 的独立游戏制作 Skill。** 从玩家的第一个动作开始，设计关卡、角色表演、光影和声音，再用实际输入逐关验证。

![《山有回声》云渡，巨鲲驮着飞檐掠过落日，两岸之间悬着一座绳桥](docs/screenshots/echo-clouds.webp)

*《山有回声》· 云渡　｜　三维像素实机剧照*

[安装](#安装) · [实机画面](#实机画面) · [制作手册](#制作手册) · [回放对比](#回放对比)

## 安装

把下面这句话发给 Codex。

```text
请从 https://github.com/promptwhisper/shanhai-forge 安装 Skill，名称为 shanhai-forge。
```

也可以用已配置 GitHub SSH 的终端安装。

```sh
git clone git@github.com:promptwhisper/shanhai-forge.git "${CODEX_HOME:-$HOME/.codex}/skills/shanhai-forge"
```

重新打开 Codex，在游戏项目里输入 `$shanhai-forge`，写下想做的体验。已有项目可以直接指定最希望改好的一段。

**从零做一关**

```text
$shanhai-forge 做一款能在手机上玩的横版游戏。孩子放风筝给江对岸送信，
风向只能从水纹、芦苇和衣摆看出来。先做一个能走通、能失手、能重试的桥洞关卡。
```

**给现有游戏做一次精修**

```text
$shanhai-forge 保留现有剧情和谜底。检查每一关里玩家真正要做的判断，
找出换了场景却仍在重复的机关。先改最雷同的两关，用键盘和触屏各走一遍。
```

## 实机画面

这套方法从下面三款游戏的制作与返工中整理而来。《牧雷》和《追夸父的孩子》取自实际游玩回放。《山有回声》使用游戏内的角色、光照和动作，另设摄影机位拍摄。仓库提供制作方法与检查工具，三款游戏的源码和素材包不随仓库分发。

### 牧雷 · 两个角色怎样互相借力

| ![赤龙掠过暮色，龙女与雷羊沿雷索腾跃](docs/screenshots/mulei-lightning.webp) | ![巨龙睁眼，雷羊立在高处牵引下方的龙女](docs/screenshots/mulei-teammates.webp) |
| --- | --- |
| 雨归洞庭 | 逆鳞向上 |

把雷羊留在高处，它就成了龙女荡过去的支点。检查这一关时，沿着雷索看两端的接触点，再试一次中途松手。画出来的弧线、角色的受力和玩家能抵达的平台要对得上。

### 追夸父的孩子 · 让巨物改变解法

| ![阿禾的红巾向后飞起，大鹏从峡谷间掠过](docs/screenshots/kuafu-wind.webp) | ![阿禾举起白壶，光线落进夸父的瞳孔](docs/screenshots/kuafu-sun.webp) |
| --- | --- |
| 借风过崖 | 把落日送进眼睛 |

一处看风，另一处对光。玩家要从红巾的方向判断起跳时机，也要能从壶口和眼中的亮点判断是否对准。把音乐、震动和粒子全部关掉，再看这两个问题还能不能答出来。

### 山有回声 · 从一座山到一双手

| ![沉香手提灯笼，站在巨型兽炉前](docs/screenshots/echo-furnace.webp) | ![沉香与母亲的皮影隔山伸手，指尖在灯下相接](docs/screenshots/echo-hands.webp) |
| --- | --- |
| 炉前 | 隔山触掌 |

拉远镜头，巨炉的牙比少年还高。推近镜头，两个人的指尖得碰在一起。开场敲门的两声相隔多久由玩家决定，重逢时母亲按同样的节奏轻拍他的背。

## 制作手册

从 [SKILL.md](SKILL.md) 开始，也可以直接按问题查阅。

| 要解决的问题 | 方法 |
| --- | --- |
| 关卡换了地图，解法却没变 | [关卡与叙事](references/levels.md) · 核心道具、伙伴分工、回路、失败与恢复 |
| 选了画风，资产放在一起却不协调 | [20 种画风](references/styles.md) · 配色、材质与制作代价 |
| 角色呆、脚底滑、转到背面就穿帮 | [角色表演与三维像素](references/acting.md) · 剪影、支撑脚、目光、抓握 |
| 画面很精致，玩家却找不到路 | [九种布光示范](references/light.md) · 用光线和材质提示路径 |
| 跳跃飘、重击轻、镜头晃 | [实机手感](references/play.md) · 调参顺序和对照试验 |
| 音乐提前播完，关键动作却听不清 | [声音与节奏](references/audio.md) · 分段配乐、接触音和留白 |
| 手机控件遮挡目标，更新后旧关卡出错 | [实现与验收](references/delivery.md) · 设备、存档、逐关复测与交付 |

## 回放对比

改完角色动作或光照，想确认原来的路线还能走通，可以在新旧两版回放同一组输入，分别导出按逻辑步排列的 JSONL 状态记录。

```json
{"tick":0,"state":{"player":[12,30],"support":"pier","held":false,"events":[]}}
{"tick":1,"state":{"player":[13,30],"support":"pier","held":true,"events":["line.grab"]}}
```

在仓库根目录运行，使用 Python 3 标准库即可。

```sh
python3 scripts/compare_runs.py before.jsonl after.jsonl --epsilon 0.0001
```

[对比脚本](scripts/compare_runs.py) 会指出第一次发生差异的逻辑步和字段。游戏需要自行记录和回放输入。画面、声音与触控体验仍需在运行中的游戏里检查。
