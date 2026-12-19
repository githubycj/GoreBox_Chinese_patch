# GoreBox 简体中文汉化补丁

GoreBox 非官方简体中文汉化补丁（Unity 6000.3.8f1 / IL2CPP），覆盖界面、菜单、提示与生成菜单物体名称，支持一键安装与一键还原。

![version](https://img.shields.io/badge/version-1.3-blue)
![Unity](https://img.shields.io/badge/Unity-6000.3.8f1%20%2F%20IL2CPP-black)
![platform](https://img.shields.io/badge/platform-Windows-0078d4)
![license](https://img.shields.io/badge/license-Apache--2.0-green)

![设置页汉化效果](验证截图/设置页_汉化生效.png)

## 特性

- **静态文本**：15,822 处（TMP、UGUI Text、Tooltip、下拉选项、通知模板），去重 2,298 条，已译 2,131 条
- **物体名称**：生成菜单 34 个分类、1,637 条显示名，已译 1,608 个唯一名称
- **字体修复**：开启 TMP 多图集，缺失汉字由内置 DroidSansFallback 动态生成；处理了 `Localizer` 用英文覆盖设置页/主页文本的问题
- **安全可逆**：自动备份原版、SHA-256 校验、原子写入；文件被第三方工具修改过时拒绝覆盖

## 下载与安装

1. 前往 [Releases](../../releases) 下载 `GoreBox_CN_Patch_v1.3.zip`

2. 将补丁解压到游戏根目录下的 `GoreBox_CN_Patch` 文件夹
   （即 `<Steam 库>\steamapps\common\GoreBox\GoreBox_CN_Patch`，与 `GoreBox.exe` 同级）

3. 双击 `GoreBox_CN_Patch/一键安装汉化.bat`；还原原版：双击 `一键还原原版.bat`；查看状态：`查看汉化状态.bat`

命令行（在 `GoreBox_CN_Patch` 目录内执行，需 Python 3）：

```bash
python patch_tool.py apply     # 安装汉化
python patch_tool.py restore   # 还原原版
python patch_tool.py status    # 查看状态
python patch_tool.py verify    # 校验补丁与备份散列
```

> 本仓库仅存放脚本、文档、对照表与截图；757 MB 的汉化资源包通过 Releases 分发。

## 适配版本

| 项 | 值 |
|---|---|
| 游戏 | GoreBox（Steam，F²Games） |
| 引擎 | Unity 6000.3.8f1 / IL2CPP |
| 目标文件 | `GoreBox_Data/data.unity3d` |
| 原版 SHA-256 | `df1deb8e0c4df43ecfdf349b8c19d8100910729128d6a01034f538584c03c253` |
| 汉化后 SHA-256 | `bb3b679868b53f317cd3203d3ee57b0f4f80c40f61520bbfc518055dcf109439` |

游戏更新导致散列变化时会拒绝安装，避免损坏文件。完整原理与校验记录见 [docs/详细说明.md](docs/详细说明.md)。

## 已知限制

- 设置页由脚本实时拼接的滑块标题（如 `Field Of View - 90`）位于加密 IL2CPP 元数据中，未汉化
- 未覆盖：成就 `AchievementSO` 文本、mod.io 在线内容、玩家自定义输入
- 13 条长段落超出 120 宽度阈值，依赖 TMP 自动换行或缩放显示

## 仓库结构

```
GoreBox_CN_Patch/
├── 一键安装汉化.bat / 一键还原原版.bat / 查看汉化状态.bat
├── patch_tool.py          # 安装 / 还原 / 状态 / 校验
├── manifest.json          # 散列、统计与校验记录
├── 翻译对照表.csv          # 2,298 条静态文本原文 / 译文
├── 物体名称对照表.csv      # 1,622 条物体显示名原文 / 译文
├── 验证截图/              # 实机验证截图
└── docs/详细说明.md       # 实现原理与校验记录
```

## 反馈与贡献

欢迎提交 Issue / PR 修正翻译错误，请注明游戏版本并附截图。

## 示例图片:
![场景道具汉化效果](验证截图/生成菜单_场景道具_汉化.png)
![NPC汉化效果](验证截图/生成菜单_NPC_汉化.png)
![武器汉化效果](验证截图/生成菜单_武器_汉化.png)

## 免责声明与许可

- 非官方汉化，仅供学习交流，与 F²Games 无关
- 游戏本体及相关素材版权归原作者所有，不包含在本仓库授权范围内；请勿用于商业用途
- 本仓库代码与文档采用 [Apache License 2.0](LICENSE)

## Star History

[![Star History Chart](https://api.star-history.com/chart?repos=githubycj/gorebox_chinese_patch&type=date&legend=bottom-right)](https://www.star-history.com/?repos=githubycj%2Fgorebox_chinese_patch&type=date&legend=bottom-right)
