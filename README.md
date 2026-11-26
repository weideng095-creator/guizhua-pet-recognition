# 归爪宠物识别迭代 · Codex Skill

用于维护宠物照片识别流程的开源技能。它把实图复现、独立留出评测、浏览器交互回归和发布验收连成一个流程，适用于猫狗品种候选、可见外貌、相似线索筛选和首次加载性能。

## 安装

将仓库克隆到你的 Codex 技能目录。

```sh
mkdir -p ~/.codex/skills
git clone https://github.com/weideng095-creator/guizhua-pet-recognition.git ~/.codex/skills/guizhua-pet-recognition
```

Windows PowerShell

```powershell
$skills = Join-Path $HOME '.codex/skills'
New-Item -ItemType Directory -Force -Path $skills | Out-Null
git clone https://github.com/weideng095-creator/guizhua-pet-recognition.git (Join-Path $skills 'guizhua-pet-recognition')
```

在 Codex 中用 `$guizhua-pet-recognition` 调用。实际修改需要可用的应用源码，实图验证需要浏览器和有使用许可的样本，原站发布需要对应权限。

## 使用

在你获准维护的工作区中发起任务，例如

> $guizhua-pet-recognition 复现这组猫狗照片的品种误判。用独立样本比较修改前后的正确、错误和未判定数量，先在本地验证。

> $guizhua-pet-recognition 用三张实图比较冷启动与缓存复用。记录首个外貌结果耗时、总耗时和模型请求，复测多宠裁剪。

技能默认以归爪为验证目标。复用到其他寻宠项目时，更新 `SKILL.md` 的路由描述及 `references/verification.md` 的站点入口，再按自己的站点权限执行。

## 品种对照

用相同的案例 ID 和已知品种准备两份 JSON 数组。每条记录包含 `id`、`expected` 和 `candidate`。示例是虚构数据。

```json
[
  {"id": "case-001", "expected": "柴犬", "candidate": "柴犬"},
  {"id": "case-002", "expected": null, "candidate": null}
]
```

`expected: null` 用于事先明确应保留不确定的对照样本。`candidate: null` 表示系统未给出品种候选。已知标签有争议的照片可另存为探索样本。

```sh
python scripts/score_trials.py baseline.json candidate.json
```

脚本仅依赖 Python 3 标准库。它将正确、错误、未判定与对照组误报分别计数，并在两个输入的样本或真值不一致时退出。

## 贡献

欢迎提交可复现的工作流改进或评测工具修复。请说明输入条件、预期结果、实际结果和验证方法。涉及真实照片时，请使用能公开分享的样本。

本仓库的技能、文档和脚本采用 [MIT 许可证](LICENSE)。外部照片、数据集和模型遵循各自的许可。
