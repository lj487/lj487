<p align="center"><img src="assets/profile-hero.svg" alt="LJ487 · Piko 与 CloudSub" width="960"></p>

<p align="center">这里放两个项目：Piko 用来浏览和播放 PikPak 网盘里的视频，CloudSub 用来给云盘里的媒体补字幕。</p>
<p align="center"><a href="README.en.md"><strong>English</strong></a> · <a href="#精选项目">项目</a> · <a href="#公开项目动态">动态</a> · <a href="https://github.com/lj487?tab=repositories">全部仓库</a></p>

## 精选项目

[![Piko · PikPak 客户端](assets/piko-card.svg)](https://github.com/lj487/piko/releases)

**[下载安装包](https://github.com/lj487/piko/releases)** · [源码](https://github.com/lj487/piko) · [反馈问题](https://github.com/lj487/piko/issues) · [AGPL-3.0](https://github.com/lj487/piko/blob/main/LICENSE)

这是我基于 [NihilDigit/piko](https://github.com/NihilDigit/piko) 维护的分支。平时找视频，可以先搜片名，也可以从人物页翻作品；首页、人物和片库用的是同一套搜索。人物资料先读本地索引，云端有更新再到后台核对，打开列表不用先等一次联网。iPhone 上碰到视频还在加载，也可以先切到兼容播放。

**怎么装：** Windows 上，Intel / AMD 电脑选 x64，Windows on ARM 选 ARM64。MSI 是安装包，7z 是便携包。iOS 的 IPA 没有签名，需要自己签名后才能安装。以[对应版本的发布说明](https://github.com/lj487/piko/releases)为准。

[![CloudSub · 本地字幕生成](assets/cloudsub-card.svg)](https://github.com/lj487/cloudsub#readme)

**[安装与配置](https://github.com/lj487/cloudsub#readme)** · [源码](https://github.com/lj487/cloudsub) · [反馈问题](https://github.com/lj487/cloudsub/issues) · [MIT](https://github.com/lj487/cloudsub/blob/main/LICENSE)

如果网盘里有一段没字幕的视频，可以把 WebDAV 地址、OpenList 的 WebDAV 接口，或单个媒体的 HTTP 直链填进配置。CloudSub 把媒体临时下载到本机，用 faster-whisper 生成原文 SRT；需要中文字幕时，再选本地模型或外部翻译 API。

第一次可以只跑一个文件，先看看识别效果：

```sh
cloudsub run --config config.local.toml --limit 1
```

字幕默认留在 `.local/subtitles`。已有原文 SRT 时，重跑可以复用，不必再识别一遍。默认不会写回网盘。打开外部翻译时，字幕文本会发给你配置的服务；普通网页播放地址也不能当媒体直链用。

## 技术工具箱

![Kotlin · Python · WebDAV · GitHub Actions](assets/profile-toolkit.svg)

Piko 用 Kotlin，CloudSub 是 Python 命令行工具。要报问题的话，Piko 请带上版本、设备和出问题的那一步；CloudSub 请注明是 WebDAV、OpenList 还是 HTTP 直链。贴日志前记得删掉账号、令牌和带签名的链接。

## 公开项目动态

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects-dark.svg">
  <img src="assets/projects-light.svg" alt="Piko 和 CloudSub 的星标、Fork 与最新正式版本" width="960">
</picture>

<sub>GitHub Actions 定期更新，仅统计上面两个公开仓库。</sub>

[贡献记录](https://github.com/lj487?tab=overview) · [全部仓库](https://github.com/lj487?tab=repositories)
