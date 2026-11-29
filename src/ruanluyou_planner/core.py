"""Core local timezone/environment checker and soft-router multi-SSID isolation planner."""
from __future__ import annotations

import datetime
import json
import locale
from pathlib import Path
from typing import Any, Dict, List

DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[2] / "configs" / "router_profiles.json"


def load_profiles(path: Path = DEFAULT_CONFIG_PATH) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def build_isolation_plan(devices: int = 3, region: str = "US") -> Dict[str, Any]:
    cfg = load_profiles()
    reg = region.upper()
    now = datetime.datetime.now().astimezone()
    utc_h = round(now.utcoffset().total_seconds() / 3600.0, 1) if now.utcoffset() else 0.0
    loc = locale.getlocale()[0] or "Unknown"

    expected = cfg["region_expected_utc"].get(reg)
    tz_conflict = bool(expected and not (expected[0] <= utc_h <= expected[1]))

    presets = [
        ("开发主力机 / 电脑", "LAN-PORT-1 (网线直连)", "Claude Max / Meta BM 广告管理", "独享静态家宽 (¥299/月)"),
        ("TikTok 直播专用机", f"WANHE-{reg}-LIVE-01", "TikTok 带货直播 / 短视频", "TikTok 直播独享专线 (¥699/月)"),
        ("WhatsApp 外贸主手机", f"WANHE-{reg}-WA-02", "WhatsApp Business 外贸大号", "独享静态家宽 / 软路由隔离"),
    ]
    rows: List[Dict[str, Any]] = []
    for i in range(1, max(1, devices) + 1):
        role, ssid, biz, plan = presets[(i - 1) % len(presets)]
        if i > len(presets):
            role = f"运营扩展机 #{i}"
            ssid = f"WANHE-{reg}-OPS-{i:02d}"
        rows.append({"device_index": i, "role": role, "ssid_or_port": ssid, "workload": biz, "recommended_tier": plan})

    return {
        "updated_at": cfg["updated_at"],
        "region": reg,
        "local_utc_offset": utc_h,
        "local_locale": loc,
        "timezone_conflict": tz_conflict,
        "devices": rows,
        "tools_url": cfg["tools_url"],
        "portal_url": cfg["portal_url"],
    }


def format_markdown(plan: Dict[str, Any]) -> str:
    lines = [
        f"# 2026 跨境防封体检与软路由一机一 WiFi 物理隔离表（目标区：{plan['region']}）",
        f"- 本机当前时区: `UTC{plan['local_utc_offset']:+g}` | 系统语言: `{plan['local_locale']}`",
    ]
    if plan["timezone_conflict"]:
        lines.append(f"- **[高危提醒]** 本机时区与目标区 `{plan['region']}` 不一致，登录 TikTok / Claude 前务必对齐设备时区与语言，且拔除国内 SIM 卡！")
    else:
        lines.append(f"- **[PASS]** 时区与目标区 `{plan['region']}` 匹配。")
    lines += [
        "",
        "## 软路由物理隔离分配表（手机连专属 WiFi / 电脑插网口，零代理 App）",
        "| 设备序号 | 推荐绑定专属 SSID / 网口 | 业务角色 | 建议网络规格 |",
        "| :---: | :--- | :--- | :--- |",
    ]
    for row in plan["devices"]:
        lines.append(f"| #{row['device_index']} | `{row['ssid_or_port']}` | {row['role']}（{row['workload']}） | {row['recommended_tier']} |")
    lines += [
        "",
        f"- 免费在线测速/抖动/FingerprintJS/WebRTC 体检：{plan['tools_url']}",
        f"- 查看全托管软路由套餐（季付免 ¥1,999 硬件+免费安装+全天候运维）：{plan['portal_url']}",
    ]
    return "\n".join(lines)
