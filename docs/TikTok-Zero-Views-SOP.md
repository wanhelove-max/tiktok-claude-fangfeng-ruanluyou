# TikTok 发视频 0 播放 & 直播间限流 4 步排查 SOP

> 线上图文排错专题：[https://ai.wanhe.info/troubleshoot/tiktok-zero-views-network-fix/](https://ai.wanhe.info/troubleshoot/tiktok-zero-views-network-fix/)

## 第一步：排查手机硬件与 SIM 卡残留（最容易被忽略！）
1. **必须彻底拔出中国大陆 SIM 卡**（不要指望开飞行模式，基站 MCC/MNC 缓存仍可能被读取）；
2. **手机定位关闭 + 系统语言与时区严格对齐目标区**（做美区则选 English (US) + 对应美国城市时区）；
3. 重装 TikTok 前先抹掉旧设备残留缓存，切勿拿之前已被限流/封号的手机直接换号裸登。

## 第二步：检测出口 IP 属性与上行抖动
1. 打开 [WANHE 免费跨境测速与防封体检](https://ai.wanhe.info/tools/network-check/)，重点看 **上行带宽（Upload Mbps）** 和 **延迟抖动（Jitter ms）**：
   - 推流直播建议上行持续稳定 ≥ 15 Mbps、Jitter < 30 ms；
   - 若测出 WebRTC 泄漏或 IP 属机房 IDC 段，TikTok 新号首条视频极大概率直接落入 0 播放冷宫。
2. 远离手机端免费/廉价代理软件（后台易掉线漏真实 IP），优先采用 **预调软路由专属 WiFi 直连**（[查看方案](https://ai.wanhe.info/network-env/)）。

## 第三步：核验内容去重与前 3 条测试节奏
1. 新号注册完前 48 小时像正常本地人一样刷 For You、偶尔点赞完播，不要秒改资料秒发 5 条带货视频；
2. 严禁直接搬运无剪辑的国内短视频，确保 MD5、帧率、画幅、音轨与字幕本地化重制。

## 第四步：确认是否触发广告/违禁词风控
带货口播和字幕中若含极限绝对词或前后对比承诺，一样会限流不推流；发布前可用 [免费中英广告违禁词雷达](https://ai.wanhe.info/tools/ad-compliance/) 先扫一遍脚本。
