"""Load and validate the flight search configuration."""

import json
import sys
from pathlib import Path
from typing import Any


CONFIG_PATH = Path(__file__).with_name("config.json")
REQUIRED_FIELDS = ("origin", "destination", "departure_date", "cabin")
AIR_CHINA_HOMEPAGE = "https://www.airchina.com.cn/"


def load_config(config_path: Path) -> dict[str, Any]:
    """Read a JSON configuration file and return its contents."""
    try:
        with config_path.open("r", encoding="utf-8") as config_file:
            config = json.load(config_file)
    except FileNotFoundError as exc:
        raise ValueError(f"找不到配置文件：{config_path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"配置文件不是有效的 JSON（第 {exc.lineno} 行，第 {exc.colno} 列）。"
        ) from exc

    if not isinstance(config, dict):
        raise ValueError("配置文件的顶层内容必须是一个 JSON 对象。")

    return config


def validate_config(config: dict[str, Any]) -> None:
    """Ensure every required field exists and has a non-empty value."""
    missing_fields = [
        field
        for field in REQUIRED_FIELDS
        if field not in config
        or not isinstance(config[field], str)
        or not config[field].strip()
    ]

    if missing_fields:
        field_list = "、".join(missing_fields)
        raise ValueError(f"配置不完整，请填写以下配置项：{field_list}")


def print_config(config: dict[str, Any]) -> None:
    """Print the validated configuration in a readable format."""
    print("当前票价查询配置：")
    for field in REQUIRED_FIELDS:
        print(f"- {field}: {config[field]}")


def open_air_china_homepage() -> None:
    """Open the Air China homepage briefly in a visible Chromium window."""
    try:
        from playwright.sync_api import Error as PlaywrightError
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise RuntimeError(
            "尚未安装 Playwright，请按照 README.md 中的说明完成安装。"
        ) from exc

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=False)
            try:
                page = browser.new_page()
                page.goto(AIR_CHINA_HOMEPAGE, wait_until="domcontentloaded")
                page.wait_for_timeout(5_000)
            finally:
                browser.close()
    except PlaywrightError as exc:
        raise RuntimeError(f"Playwright 运行出错：{exc}") from exc


def main() -> int:
    """Run the configuration loading and validation flow."""
    try:
        config = load_config(CONFIG_PATH)
        validate_config(config)
    except (OSError, ValueError) as exc:
        print(f"配置错误：{exc}", file=sys.stderr)
        return 1

    print_config(config)

    try:
        open_air_china_homepage()
    except RuntimeError as exc:
        print(f"浏览器启动失败：{exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
