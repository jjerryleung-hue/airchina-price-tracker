# 中国国航票价追踪器

这是一个用于查询中国国航官网票价的 Python 项目骨架。目前版本会读取、验证并展示行程配置，然后通过 Playwright 在可见的 Chromium 窗口中打开中国国航官网首页，等待 5 秒后关闭浏览器。程序暂时不会填写查询条件或抓取数据。

## 环境要求

- Python 3.9 或更高版本

## 安装依赖

建议先创建并激活虚拟环境，然后安装依赖：

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium
```

第一条安装 Playwright Python 包，第二条安装运行自动化所需的 Chromium 浏览器。如果提示找不到 Playwright，请重新执行以上两条命令。

## 配置行程

编辑 `config.json`，填写出发地、目的地、出发日期和舱位。所有配置项都必须为非空值。

## 运行

```bash
python3 tracker.py
```

程序会验证配置是否完整，将当前配置打印到终端，然后短暂打开中国国航官网首页。浏览器窗口会显示出来，并在约 5 秒后自动关闭。
