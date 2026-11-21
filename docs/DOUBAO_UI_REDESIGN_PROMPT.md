# 豆包执行指令：全面重做《物律远征》界面与人物动画

你正在直接操作这个项目文件夹：

`C:\Users\34818\Desktop\小游戏——物理世界奇遇记`

请完整执行本文件要求。先阅读现状，再修改代码和资源，不要只输出设计方案。

## 一、开始前必须阅读

按顺序阅读：

1. `AGENTS.md`
2. `docs/PRODUCT.md`
3. `docs/DESIGN.md`
4. `index.html`
5. `css/style.css`
6. `js/ui.js`
7. `js/app.js`
8. `js/runtime.js`
9. `js/newton.js`
10. `js/feedback.js`
11. `js/owner-analytics.js`
12. `js/owner-feedback.js`
13. `assets/sprites/README.md`、`assets/characters/README.md`、`assets/bosses/README.md`

先执行：

```powershell
git status --short
git branch --show-current
```

工作区有未提交改动时不要覆盖、回滚或删除它们。创建独立分支：

```powershell
git checkout -b design/rebuild-ui-and-animation
```

## 二、不可破坏的功能

界面重做只能改变视觉、布局、动效和可维护性，不得破坏以下能力：

- 登录、多账号切换、游客模式
- 所有者管理账号、数据中心、反馈管理
- Bug 反馈、意见反馈、我的反馈
- 章节地图、关卡列表、关卡解锁
- 存档、暂停、继续、重置、返回菜单
- 商店、角色管理、纪念品装备
- 教学动画、剧情选择、公式互动
- 物理碰撞、重力、关卡机关、Boss
- Supabase RPC 名称、参数结构、存档字段
- GitHub Actions 工作流和现有部署方式

除非确有不可替代的理由，不要修改：

- `js/api.js`
- `js/save.js`
- `server.js`
- `supabase/`
- `.github/workflows/`

不得删除 HTML 中现有元素的 `id`。不得修改 `data-screen` 值。不得重命名或删除被 JavaScript 使用的 CSS 类，除非同步修改全部调用点。

## 三、视觉方向

整体关键词：

`宇宙法则引擎 + 维度裂隙 + 精密仪器 + 像素冒险 + 高级游戏 UI`

目标风格：

- 参考 Level Devil 的清晰平台游戏构图，不照抄其画面。
- 保留 16x16 像素角色，但界面不要做成粗糙 MC 复刻。
- 主界面要像一台高精度“法则锚定器”终端。
- 地图要像可探索的维度世界地图，不要只是按钮列表。
- 游戏 HUD 可以模仿 Minecraft 的信息结构，但使用原创、非像素的克制视觉。
- 章节之间应有明显主题差异和色彩倾向。
- 不使用大量渐变球、光斑、玻璃卡片或营销落地页布局。
- 不使用米色、棕色、单一紫色或单一大面积深蓝作为整套界面的主基调。
- 卡片圆角不超过 8px。
- 文字不能溢出按钮、卡片、对话框或移动端容器。

建立并统一以下设计令牌：

- 背景层级
- 面板层级
- 主文字、次文字、禁用文字
- 主强调色、危险色、成功色、章节主题色
- 字号层级
- 间距层级
- 8px 圆角体系
- 阴影、边框、焦点环
- 快速、标准、慢速动画时长
- 键盘焦点和悬停反馈

## 四、需要重做的界面

逐一检查并重做：

1. 标题页
2. 首次游玩弹窗
3. 背景设定弹窗
4. 维度裂隙世界地图
5. 章节关卡列表
6. 教学动画舞台和人物头顶对话框
7. 知识选择题、公式拖拽、反馈状态
8. 游戏内 HUD：生命、物品栏、碎片、章节信息
9. 暂停界面、皮肤预览、用户信息
10. 通关结算、星级和奖励
11. 游戏说明页
12. 纪念品商店
13. 角色管理
14. 账号管理、多账号列表
15. 所有者账号管理全屏表格
16. 所有者数据中心
17. 所有者反馈管理
18. Bug 反馈、意见反馈、我的反馈
19. 联系开发者、章节开发中弹窗
20. 终末之诗

所有界面都必须包含以下状态：

- 默认
- 悬停
- 键盘焦点
- 按下
- 禁用
- 加载中
- 空数据
- 网络错误
- 数据过长
- 移动端窄屏

## 五、动画与交互要求

- 动效必须有明确目的，不做无意义漂浮。
- 页面切换使用短促、可打断的过渡。
- 按钮、弹窗、地图节点和关卡卡片需要一致的运动曲线。
- 支持 `prefers-reduced-motion`。
- 不因动画造成布局跳动。
- 鼠标点击区域不得小于 32x32 CSS 像素。
- 所有图标按钮必须有文字提示或 `aria-label`。
- 反馈状态不能只依赖颜色，必须同时有文字或符号。
- 游戏画面不能被底部 HUD 和右下角反馈按钮遮挡。

## 六、人物与 Boss 动画资源

角色 Sprite Sheet：

- 路径：`assets/sprites/characters/`
- 尺寸：`512x256`
- 网格：8 列 × 4 行
- 单元：`64x64`
- 逻辑像素：16x16
- 现有映射：
  - 待机：0-3
  - 跑步：4-9
  - 跳跃：10-11
  - 下落：12-13
  - 攻击：14-17

9 个角色：

- `boluo.png`：波尔
- `stardust.png`：星尘波尔
- `lava.png`：熔岩波尔
- `deep.png`：深海波尔
- `aurora.png`：极光波尔
- `dawn.png`：晨曦波尔
- `night.png`：夜幕波尔
- `meadow.png`：青野波尔
- `candy.png`：糖霜波尔

Boss Sprite Sheet：

- 路径：`assets/sprites/bosses/`
- 尺寸：`512x128`
- 网格：8 列 × 2 行
- 单元：`64x64`
- 现有映射：
  - 待机：0-3
  - 受击：8-9
  - 击败：10

6 个 Boss：

- `stone-golem.png`
- `storm-eye.png`
- `ember-serpent.png`
- `tidal-beetle.png`
- `gear-knight.png`
- `void-warden.png`

牛顿教学 Sprite Sheet：

- 路径：`assets/newton.png`
- 尺寸：`3072x1248`
- 网格：24 列 × 6 行
- 单元：`128x208`
- 必须按 `js/newton.js` 当前帧名和索引制作或同步修改帧映射。

动画素材要求：

- 透明背景。
- 硬边像素，无抗锯齿、无渐变、无 3D 光照。
- 所有角色比例一致。
- 角色轮廓一眼可区分。
- Boss 与角色风格统一，但剪影、体型、主色和攻击姿态必须明显不同。
- 不改变游戏内角色的碰撞箱尺寸。
- 如果某个 Sprite Sheet 暂时无法生成，保留原文件并让界面正常使用原动画，不能出现空白人物。

## 七、实现方式

- 主要视觉修改集中到 `css/style.css`。
- 可以重构 `js/ui.js` 和 `js/app.js` 的渲染代码，但必须保留现有函数对外行为。
- 尽量使用 CSS 完成布局和过渡，不引入大型 UI 框架。
- 不新增 npm 依赖，除非确实无法用原生方案实现。
- 不把账号密钥、邮箱授权码或 Supabase service key 写入前端。
- 不修改用户输入内容、昵称、反馈或备注的业务逻辑。
- 新增图片必须放回上述固定路径。
- 旧图片不要直接覆盖而没有备份；通过 Git 提交保留历史。

## 八、完成后的验收

依次执行：

```powershell
node --check js/ui.js
node --check js/app.js
node --check js/runtime.js
node --check js/newton.js
node --check js/feedback.js
node --check js/owner-feedback.js
node --check js/owner-analytics.js
node deploy-static.js
```

不要运行自动试玩，除非用户明确要求。

手动检查：

- 1920×1080
- 1366×768
- 390×844 手机尺寸
- 所有页面按钮可点击
- 没有文字溢出
- 没有控制台错误
- 游戏 HUD 不遮挡角色和平台
- 章节地图节点、路径、图例清晰
- 反馈入口不与 HUD、暂停按钮或对话按钮重叠
- 动画在低性能设备上仍然可用

完成后输出：

1. 修改文件清单
2. 删除或新增的图片资源
3. 未完成项
4. 已知风险
5. 手动测试结果

## 九、Git 交付

不要自动推送到 GitHub。先提交到新分支：

```powershell
git add css js index.html assets docs
git commit -m "redesign game interfaces and character animations"
git status --short
```

把分支名、提交 SHA、修改摘要和测试结果返回给用户，等待用户明确要求后再推送。