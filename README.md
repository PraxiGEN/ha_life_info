# <img src="custom_components/life_info/brand/icon.png" width="64"> 生活信息 (Life Info)

[![Release](https://img.shields.io/github/v/release/PraxiGEN/ha_life_info)](https://github.com/PraxiGEN/ha_life_info/releases)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/PraxiGEN/ha_life_info/blob/main/LICENSE)
[![HACS Custom](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://www.hacs.xyz/docs/use/repository/)
[![Home Assistant 2026.9.0 or newer](https://img.shields.io/badge/Home%20Assistant-2026.9.0%2B-41bdf5.svg)](https://www.home-assistant.io/)

**生活信息（Life Info）** 是一个面向 Home Assistant 的本地生活服务合集：把昆仑燃气、油价信息、每日内容与灾害预警收拢到同一个集成里，一次安装、统一配置入口。服务优先接入免密公开数据源，数据仅供生活信息参考。

## ✨ 核心特性

- 🎯 **一个集成，多个服务**：所有服务共用配置入口、协调器、实体平台、选项框架与持久化层；每个服务只允许一个条目，燃气户号与油价省份作为设备挂在同一条目下（一条目多设备）。
- 📋 **服务支持**：

| 服务 | 提供的信息 | 数据来源 | 设备粒度 |
| :--- | :--- | :--- | :--- |
| **昆仑燃气** | 表端 / 账户余额、欠费、账单气费、表读数、表具通信、是否可缴费（7 个传感器） | 中国石油公开接口（免密，户号 + 地区） | 每户号一台设备 |
| **油价信息** | 92 / 95 / 98 号汽油、0 号柴油省级价格 + 独立调价信息（5 个传感器） | xxapi → ApiZero → 网页（三级冗余） | 每省份一台设备 |
| **每日内容** | 每日一言、每日诗词、毒鸡汤、历史上的今天（4 个传感器） | xxapi / ApiZero / 一言官方 | 一条目一设备 |
| **灾害预警** | 地震预警、地震情报、海啸预警（3 个传感器） | Capquake 聚合（36 个源） | 一条目一设备 |

- 🔑 **免密优先**：燃气仅需户号 + 地区；油价主源与每日内容默认 xxapi 免密；灾害预警公开聚合无需 KEY。ApiZero KEY 为可选增强（匿名每日 5 次，填写后每日 20 次），油价仅影响调价预测，每日内容填写后优先 ApiZero 且「历史上的今天」强制需要 KEY（需在 ApiZero 控制台开通对应接口，否则自动降级 xxapi）。
- 🔄 **容错与降级**：油价三级源逐省回补，三源全失败才整体不可用；燃气失败在 24 小时 TTL 内沿用缓存；每日内容双源冗余、按分类 TTL 限频（一言 10 分钟 / 诗词·毒鸡汤 1 小时）、0–5 点夜间静默并按实体分键持久化；灾害预警启动快照 + WebSocket 实时增量，HTTP 轮询兜底，失败 1 小时 TTL 内沿用缓存。
- ⏱️ **可调轮询档位**：燃气 1 / 3 / 6 / 12 小时（默认 6）；油价 6 / 12 / 24 小时（默认 12）；每日内容 10 / 20 / 30 / 60 / 120 / 240 分钟（默认 10）；灾害预警 5 / 15 / 30 / 60 分钟（默认 5）。

## 📦 安装

需要 **Home Assistant 2026.9.0** 或更高版本。

### 通过 HACS / 市场安装（推荐）

本集成尚未进入市场默认列表，需先添加自定义存储库。

> 自 Home Assistant **2026.11** 起，HACS 已内置为系统自带的 **市场（Marketplace）**，位于 **设置 > 市场**；更早版本请先独立安装 [HACS](https://www.hacs.xyz/)。

1. 打开 Home Assistant，进入 **设置 > 市场**（更早版本为 HACS），点击右上角 **⋮ 菜单 > 自定义存储库**。
2. 仓库地址填入 `https://github.com/PraxiGEN/ha_life_info`，类别选择 **集成（Integration）**，点击 **添加**。
3. 搜索 **“生活信息”** 或 `Life Info`，进入详情页点击 **安装**。
4. 安装完成后进入配置向导，选择服务并填写接入信息即可使用（安装后无需重启，更新后按提示重启）。

### 手动安装（离线 / 无市场环境）

1. 从 [Releases](https://github.com/PraxiGEN/ha_life_info/releases) 下载最新的 `life_info.zip`。
2. 解压并将 `custom_components/life_info` 文件夹放入 Home Assistant 的 `custom_components` 目录。
3. 重启 Home Assistant。
4. 前往 **设置 > 设备与服务 > 添加集成**，搜索 **生活信息** 完成配置。

## 🔗 更多

- **文档：** [配置与使用指南](md/DOCS.md) | [更新历史](md/CHANGELOG.md)
- **贡献：** 欢迎提交 Issues 或 Pull Requests（欢迎提出想接入的生活信息服务），参与前请阅读 [CONTRIBUTING.md](https://github.com/PraxiGEN/.github/blob/main/CONTRIBUTING.md)。
- **AI 协作：** 在 AI 编码助手协助下完成开发。
- **免责声明：** 燃气账单、油价、每日内容文本与灾害预警信息均来自公开接口，仅供生活信息参考，不作为计费结算、交易决策、避险决策或安全判断依据；实际金额以服务方官方账单为准，灾害预警以官方发布为准。
- **许可：** [MIT](LICENSE)。

## ⭐ 支持

如果它帮到了您，欢迎点个 Star，也欢迎分享给需要的朋友。
