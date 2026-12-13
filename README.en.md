<p align="center"><img src="assets/profile-hero.svg" alt="LJ487 · Piko and CloudSub" width="960"></p>

<p align="center">Two projects here: Piko for browsing and playing videos on PikPak, and CloudSub for adding subtitles to media stored in the cloud.</p>
<p align="center"><a href="README.md"><strong>简体中文</strong></a> · <a href="#selected-projects">Projects</a> · <a href="#public-activity">Activity</a> · <a href="https://github.com/lj487?tab=repositories">All repositories</a></p>

## Selected projects

[![Piko · PikPak client](assets/piko-card.svg)](https://github.com/lj487/piko/releases)

**[Download](https://github.com/lj487/piko/releases)** · [Source](https://github.com/lj487/piko) · [Report an issue](https://github.com/lj487/piko/issues) · [AGPL-3.0](https://github.com/lj487/piko/blob/main/LICENSE)

This is my fork of [NihilDigit/piko](https://github.com/NihilDigit/piko). You can search for a title or browse someone’s work from the People view. Home, People, and Library share the same search. The People view reads its local index first and checks for cloud updates in the background. On iPhone, you can switch to the compatibility player while a video is still loading.

**Which file to download:** On Windows, pick x64 for Intel or AMD PCs and ARM64 for Windows on ARM. Use the MSI to install or the 7z for a portable copy. The iOS IPA is unsigned and needs to be signed before installation. Check the [release notes](https://github.com/lj487/piko/releases) for the build you pick.

[![CloudSub · Local subtitle generation](assets/cloudsub-card.svg)](https://github.com/lj487/cloudsub/blob/main/README.en.md)

**[Setup guide](https://github.com/lj487/cloudsub/blob/main/README.en.md)** · [Source](https://github.com/lj487/cloudsub) · [Report an issue](https://github.com/lj487/cloudsub/issues) · [MIT](https://github.com/lj487/cloudsub/blob/main/LICENSE)

If a video in your cloud drive has no subtitles, point CloudSub at a WebDAV server, an OpenList WebDAV endpoint, or a direct HTTP media link. It downloads a temporary copy and uses faster-whisper to produce an SRT locally. For Simplified Chinese subtitles, you can choose a local model or an external translation API.

Once configured, try one file before running a batch:

```sh
cloudsub run --config config.local.toml --limit 1
```

Subtitles go to `.local/subtitles` by default. A rerun can reuse an existing original-language SRT rather than transcribing again. Nothing is uploaded back to the drive by default. If you enable external translation, the subtitle text goes to that service. A video player webpage won’t work as a direct media link.

## Toolkit

![Kotlin · Python · WebDAV · GitHub Actions](assets/profile-toolkit.svg)

Piko uses Kotlin; CloudSub is a Python CLI. For a Piko bug, share the version, device, and step where it went wrong. For CloudSub, say whether you used WebDAV, OpenList, or a direct HTTP link. Remove credentials, tokens, and signed links from logs before posting.

## Public activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects-dark.svg">
  <img src="assets/projects-light.svg" alt="Stars, forks, and latest stable releases for Piko and CloudSub" width="960">
</picture>

<sub>Updated by GitHub Actions for the two public repositories above.</sub>

[Contributions](https://github.com/lj487?tab=overview) · [All repositories](https://github.com/lj487?tab=repositories)
