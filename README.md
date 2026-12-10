<div align="center">

# TikTok 0 播放 · WhatsApp 外贸防封 · Claude 防封号：双 ISP 静态家宽与预调软路由指南

**专治 TikTok 新发 0 播/直播掉帧、WhatsApp 外贸号秒封、Claude 封号与工作室多机关联**  
**附零依赖 Python 多 WiFi 物理隔离规划器 (`ruanluyou_planner`) · 单元测试 · 完整 SOP 手册**

[![最近实测](https://img.shields.io/badge/最近实测-2026--12-059669?style=flat-square)](https://isp.wanhe.info/)
[![Python 3.9+ Stdlib](https://img.shields.io/badge/Python-3.9%2B%20Zero%20Deps-2563EB?style=flat-square)](#四零基础安装与运行验证)
[![CI Tested](https://img.shields.io/badge/Unit%20Tests-unittest%20PASS-059669?style=flat-square)](#四零基础安装与运行验证)
[![License: MIT](https://img.shields.io/badge/License-MIT-09090B?style=flat-square)](LICENSE)
[![免费 IP 诊断实验室](https://img.shields.io/badge/免费%207%20路由%20IP%20体检-net.wanhe.info-0284C7?style=flat-square)](https://net.wanhe.info/)
[![企业纯净网络官网](https://img.shields.io/badge/独享双%20ISP%20与硬件软路由-isp.wanhe.info-0F172A?style=flat-square)](https://isp.wanhe.info/)
[![ClaudeGuard v2.1](https://img.shields.io/badge/ClaudeGuard-v2.1%20Win%2FMac%2FLinux-10B981?style=flat-square)](https://github.com/wanhelove-max/wanhe-claude-guard)

</div>

---

> **为什么开源这份防封避坑手册与软路由隔离规划工具？（2026-12 升级版）**
> 1. **别再拿几十块的万人共享机场去赌数万元的账号与老客户**：90% 的 TikTok 0 播放、WhatsApp 失联和 Claude 封号，根因都在「机房共享脏 IP + 手机/电脑代理断线漏真实 IP + 时区环境穿帮」；
> 2. **先免费公开验分，再按需升级**：上线全新升级的 7 路由诊断实验室 **[`https://net.wanhe.info/`](https://net.wanhe.info/)**（含 Claude/GPT/TikTok 适用度仪表盘、12 格延迟抖动条、WebRTC 防漏、Cloudflare 测速与 39 站分流规则一键复制）；
> 3. **企业级双 ISP 与预调硬件软路由独立官网上线**：访问 **[`https://isp.wanhe.info/`](https://isp.wanhe.info/)** 查看 6 国原生双 ISP 节点库存、N100 多 WiFi VLAN 物理隔离方案与 99.95% SLA 公开验分标准。

---

## 目录

1. [为什么账号总封 / 直播总卡？6 大高频惨案与根因拆解](#一为什么账号总封--直播总卡6-大高频惨案与根因拆解)
2. [免费线上 7 路由诊断实验室（先测清问题再花钱）](#二免费线上-7-路由诊断实验室先测清问题再花钱)
3. [预调企业软路由「一机一 WiFi」物理隔离拓扑图（Mermaid）](#三预调企业软路由一机一-wifi物理隔离拓扑图)
4. [零基础安装与运行验证（Windows / macOS / Linux）](#四零基础安装与运行验证)
5. [CLI 参数表、真实输出样例与仓库目录结构](#五cli-参数表真实输出样例与仓库目录结构)
6. [普通代理 vs 独享双 ISP 家宽 vs 预调硬件软路由全面对比](#六普通代理-vs-独享双-isp-家宽-vs-预调硬件软路由全面对比)
7. [高频排错 FAQ（10 题）](#七高频排错-faq10-题)
8. [实操 SOP 文档、微信架构师免费评估与 Star History](#八实操-sop-文档微信架构师免费评估与-star-history)
9. [开源协议与合规声明](#九开源协议与合规声明)

---

## 一、为什么账号总封 / 直播总卡？6 大高频惨案与根因拆解

| 序号 | 真实业务惨案 | 底层触发原因 | 根治路径 |
| :---: | :--- | :--- | :--- |
| **01** | **TikTok 新发视频死卡 0 播放** | 机房 ASN 脏 IP 段 + 手机插着国内 SIM 卡 + WebRTC 暴露真实位置 | 先在 [net.wanhe.info/tiktok/](https://net.wanhe.info/tiktok/) 测纯度，改用 [isp.wanhe.info](https://isp.wanhe.info/) 真双 ISP 静态家宽 |
| **02** | **TikTok 跨境直播间频繁掉帧、场观拉不动** | 共享节点晚高峰上行带宽崩溃、RTT 抖动 > 100 ms | 使用上行 `≥ 10 Mbps`、抖动 `≤ 20 ms` 的双 ISP 专线 + 预调软路由直连 |
| **03** | **WhatsApp 外贸号攒了几百客户突然秒封** | 脏 IP 首登 + 手机锁屏代理 App 被系统杀后台漏国内 IP + 首日高频群发 | 硬件软路由 WiFi 直连告别 App 掉线 + 严格执行 [`docs/WhatsApp-72h-Warmup.md`](docs/WhatsApp-72h-Warmup.md) |
| **04** | **Claude Pro/Max 写代码写一半被封** | 共享节点连坐 + 机场自动测速跨国漂移 + IPv6 旁路裸奔 | 独享静态家宽 + 开源 [`wanhe-claude-guard v2.1`](https://github.com/wanhelove-max/wanhe-claude-guard) 防火墙锁死；或直接用 [¥999 美服云端工作空间](https://sub.wanhe.info/claude/) |
| **05** | **工作室员工忘开手机代理 → 整批矩阵连坐** | 依赖人工手动开关客户端，1 次误操作污染全组账号 | 硬件级多 WiFi VLAN 物理隔离：1 个直播间/工位连固定专属 SSID，断流即阻断 |
| **06** | **买到市面廉价「广播伪住宅 IP」用一周掉分** | 机房段广播改地理信息且 5–30 人暗箱复用 | 坚持「交付前在 [net.wanhe.info](https://net.wanhe.info/) 现场公开验分 ≥ 95 且 0 合租」 |

---

## 二、免费线上 7 路由诊断实验室（先测清问题再花钱）

我们在 **[https://net.wanhe.info/](https://net.wanhe.info/)** 开放了零登录、零后端日志存储的 7 路由多页体检站：

| 诊断子页 | 直达链接 | 核心检测能力 |
| :--- | :--- | :--- |
| **综合诊断台** | [net.wanhe.info](https://net.wanhe.info/) | 3 大场景圆环适用度仪表盘（Claude/GPT · TikTok · 社媒广告）+ 6 节点 12 格延迟波动 + 本机历史 IP 对比 |
| **Claude 专项体检** | [net.wanhe.info/claude/](https://net.wanhe.info/claude/) | 三路出口 IP 交叉定位 + Anthropic 禁区红线 + Trust Score 评分 |
| **TikTok 0 播排查** | [net.wanhe.info/tiktok/](https://net.wanhe.info/tiktok/) | 区分原生住宅 ISP 与机房 ASN + 时区语言一致性核查 |
| **39 站分流规则表** | [net.wanhe.info/rules/](https://net.wanhe.info/rules/) | 覆盖 AI / 社媒 / 支付与 KYC / 广告电商 / 开发云，一键复制 Clash / Clash Party YAML &amp; sing-box JSON |
| **WebRTC 防漏检测** | [net.wanhe.info/webrtc/](https://net.wanhe.info/webrtc/) | 多 STUN 节点真实 IP 泄露排查 + 浏览器环境指纹一致性检查 |
| **全球测速与抖动** | [net.wanhe.info/speedtest/](https://net.wanhe.info/speedtest/) | 实测下载、直播上行推流带宽、RTT 延迟与 Jitter 抖动 |

---

## 三、预调企业软路由「一机一 WiFi」物理隔离拓扑图

```mermaid
flowchart LR
    ISP["办公室宽带 / 光猫"] --> R["预调 N100 企业硬件软路由<br/>顺丰直发 · 插电插网线 3 分钟上手<br/>内置断流硬阻断 · 0 命令行操作"]
    R -->|"LAN-PORT-1 网线直连"| D1["开发主力电脑<br/>Claude Max / Meta BM 管理<br/>绑定独享双 ISP 出口 #1"]
    R -->|"WiFi: WANHE-US-LIVE-01"| D2["TikTok 美区直播手机<br/>手机免装任何代理软件<br/>绑定美区直播专线 #2"]
    R -->|"WiFi: WANHE-US-WA-02"| D3["WhatsApp 外贸主手机<br/>锁屏通宵永不掉线漏 IP<br/>绑定独立住宅出口 #3"]
    R -->|"WiFi: WANHE-US-OPS-04+"| D4["矩阵扩展设备 #4–#12<br/>按国家与业务线逐台隔离"]
```

---

## 四、零基础安装与运行验证

### 前置依赖
- **Python 3.9+**（纯标准库，0 第三方包；Windows 安装 [Python 官方版](https://www.python.org/downloads/windows/) 并勾选 `Add python.exe to PATH`；macOS `brew install python`；Linux `sudo apt install python3`）。

```bash
git clone https://github.com/wanhelove-max/tiktok-claude-fangfeng-ruanluyou.git
cd tiktok-claude-fangfeng-ruanluyou

# 1. 运行内置单元测试
python -m unittest discover -s tests -v

# 2. 为 5 台美国（US）跨境设备生成物理隔离 SSID 规划表并核对本机时区冲突
python scripts/network_risk_audit.py --devices 5 --region US

# 3. 为英国（UK）团队生成 JSON 格式规划数据
python scripts/network_risk_audit.py --devices 4 --region UK --json
```

---

## 五、CLI 参数表、真实输出样例与仓库目录结构

### 参数表（`scripts/network_risk_audit.py`）

| 参数 | 类型 / 默认值 | 说明 |
| :--- | :---: | :--- |
| `--devices` | `int`（默认 `3`） | 需要物理隔离的手机/电脑总台数，自动分配 `LAN-PORT-1`、`WANHE-{REGION}-LIVE-01`、`WANHE-{REGION}-WA-02` 及扩展 `OPS-04+` |
| `--region` | `str`（默认 `US`） | 目标业务地区代码：`US` / `UK` / `DE` / `JP` / `SG` |
| `--json` | 开关（默认 `False`） | 输出结构化 JSON 隔离方案与本机时区冲突状态 |

### 真实仓库目录树
```text
tiktok-claude-fangfeng-ruanluyou/
├── src/ruanluyou_planner/core.py      # 时区核查与多 WiFi 物理隔离表生成引擎
├── scripts/network_risk_audit.py      # CLI 命令行入口
├── configs/router_profiles.json       # 目标国家 UTC 基线与推荐配置
├── docs/
│   ├── TikTok-Zero-Views-SOP.md       # TikTok 发视频 0 播放 4 步排查 SOP
│   └── WhatsApp-72h-Warmup.md         # WhatsApp 外贸号 72 小时养号防封 SOP
├── tests/test_cli.py                  # 自动化单元测试
├── assets/wechat-qr.png               # 架构师微信二维码
├── pyproject.toml
├── CHANGELOG.md
└── LICENSE                            # MIT License
```

---

## 六、普通代理 vs 独享双 ISP 家宽 vs 预调硬件软路由全面对比

| 档位与方案 | 价格参考 | 核心配置与亮点 | 适合人群 |
| :--- | :---: | :--- | :--- |
| **个人独享静态双 ISP 家宽** | **¥299 / 月起** | 6 大主区（美/英/新/日/德/台）严格 1 客 1 出口、0 共享、支持 `net.wanhe.info` 现场验分 | 独立开发者（Claude/Codex/Cursor）、外贸个人号、单店运营 |
| **预调企业硬件软路由 + 双 ISP** | **¥699 / 月**（季付免费送价值 ¥1,999 N100 软路由；单购硬件套件 ¥899 起） | 顺丰到手插电连 WiFi 即用、手机免装代理、上行 ≥ 10 Mbps &amp; 抖动 ≤ 20 ms、08–24h 专席工程师运维 | TikTok 跨境直播间、短视频矩阵、小微跨境团队 |
| **企业多国矩阵 VLAN 隔离集群** | **按需定制（书面 SLA）** | 单机或机架输出 3–12+ 个独立国家隔离 WiFi，同步隔离 Meta BM、TK 矩阵房、Amazon 多店与研发组 | 跨境公司、MCN 直播基地、多国研发与投流工作室 |

👉 查看完整 6 国节点库存、硬件规格与 99.95% SLA 标准：**[https://isp.wanhe.info/](https://isp.wanhe.info/)**

---

## 七、高频排错 FAQ（10 题）

1. **我是完全不懂技术的跨境老板/主播，预调软路由拿回来真的能自己装上吗？** 能！发货前工程师已刷好分流、防漏锁死与各个国家的 WiFi 名称，顺丰到手只需要把电源线和网线插到办公室现有光猫/主路由上，手机搜对应 WiFi 输密码就能用，全程免费 1 对 1 微信视频/远程指导验收。
2. **手机连上预调软路由的 WiFi 后，还需要拔掉国内电话卡吗？** 做 **TikTok** 强烈建议拔掉国内 SIM 卡（或插目标国废卡）并关闭系统定位、将手机语言与时区对齐目标国家；做 WhatsApp 外贸或日常办公则按 [`docs/WhatsApp-72h-Warmup.md`](docs/WhatsApp-72h-Warmup.md) 执行即可。
3. **软路由如果某天上游线路出现波动，会不会悄悄切回国内宽带导致我封号？** 不会。企业预调软路由内置 **Fail-Closed 断流防漏硬锁死策略**，线路异常时直接阻断该网段出站，绝不回落国内真实 IP。
4. **一台 N100 四网口软路由最多能稳定带多少台手机和电脑？** 四网口标准版稳定带机 `15–25` 台并可划分 `1–4` 组独立国家 WiFi；`50–120` 台整层办公室或 `6–12+` 独立国家矩阵可选六网口企业集群版（见 [isp.wanhe.info/soft-router/](https://isp.wanhe.info/soft-router/)）。
5. **如何证明给我的真是独享静态双 ISP 家宽，而不是合租机房 IP？** 交付前直接连上你的专属出口打开 **[net.wanhe.info](https://net.wanhe.info/)** 公开核验 4 项硬指标：三路 IP 一致性、双 ISP 原生 ASN 与 ≥ 95 纯净分、WebRTC 0 泄露、实测上行抖动；不达标拒绝交付或 100% 退换。
6. **我只想给一台 Windows / macOS / Linux 电脑稳跑 Claude Code，需要买软路由吗？** 不一定需要硬件！单机开发可以选择 **独享双 ISP 家宽（¥299/月起）+ 免费开源 [`WANHE-ClaudeGuard v2.1`](https://github.com/wanhelove-max/wanhe-claude-guard)**，或者更省心直接选 **[Claude + 纯净网封号退款档（¥699/月）](https://sub.wanhe.info/claude/)** / **[含 44 美元美服私人云端工作空间（¥999/月）](https://sub.wanhe.info/claude/)**。
7. **为什么 `network_risk_audit.py` 提示我 `timezone_conflict: true`？** 说明你当前电脑系统时区与指定的 `--region` 不一致（例如电脑是 `UTC+8` 但目标区是 `US` 的 `UTC-8~-4`），登录前请用独立浏览器或 ClaudeGuard 对齐时区。
8. **Clash Verge / Clash Party / sing-box 的防封分流规则怎么写？** 不用自己手写，直接去 **[https://net.wanhe.info/rules/](https://net.wanhe.info/rules/)** 一键复制覆盖 39 个核心站点的 YAML / JSON 规则。
9. **直播半夜遇到抖动或想临时加一条新国家线路找谁？** 所有企业与软路由方案均直连 **08:00–24:00 微信专席网络工程师**，分钟级远程排查与备援切换。
10. **在哪里免费领取完整的防封图文手册？** 微信扫码下方二维码备注 **`ISP`** 或 **`Net`** 即可免费领取。

---

## 八、实操 SOP 文档、微信架构师免费评估与 Star History

- 🎬 **TikTok 发视频 0 播放 4 步排查 SOP**：[`docs/TikTok-Zero-Views-SOP.md`](docs/TikTok-Zero-Views-SOP.md)
- 💬 **WhatsApp 外贸号 72 小时养号防封 SOP**：[`docs/WhatsApp-72h-Warmup.md`](docs/WhatsApp-72h-Warmup.md)
- 🌐 **免费 7 路由 IP 诊断站**：[https://net.wanhe.info/](https://net.wanhe.info/) · **企业纯净网络官网**：[https://isp.wanhe.info/](https://isp.wanhe.info/)

把您在 `net.wanhe.info` 测出的诊断截图发给网络架构师，免费帮您评估适合独享双 ISP、直播专线还是预调多 WiFi 硬件软路由：

<p align="left">
  <img src="assets/wechat-qr.png" alt="WANHE AI 防封网络架构师微信二维码" width="180" />
</p>

### Star History

[![Star History Chart](https://api.star-history.com/svg?repos=wanhelove-max/tiktok-claude-fangfeng-ruanluyou&type=Date)](https://star-history.com/#wanhelove-max/tiktok-claude-fangfeng-ruanluyou&Date)

---

## 九、开源协议与合规声明

- 基于 **[MIT License](LICENSE)** 开源 © 2026 [WANHE AI](https://ai.wanhe.info/)。
- 本仓库代码与文档仅用于跨境合规业务网络环境排查、局域网多设备隔离规划与防误操作安全治理。
