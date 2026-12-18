# omarchy-kurenai

Kurenai is a crisp light theme for [Omarchy Linux](https://omarchy.org/) (4.5+) based on the [Lupine v2](https://github.com/bjarneo/omarchy-lupine-v2-theme) paper-white light architecture, reimagined with Japanese crimson red (`#d62828`) and vermilion orange (`#e85d24`) accents over sumi-ink neutrals (`#fafafa` / `#212121`).

## Installation

Install directly using the Omarchy CLI:

```bash
omarchy theme install https://github.com/leonardobetti/omarchy-kurenai
```

## Compatibility (Omarchy 4.5+)

This theme uses Omarchy's centralized `colors.toml` palette to automatically theme all supported Omarchy 4.5 software, plus bundled configs for extra apps:

- **Desktop & Shell**: Omarchy Shell (bar, notifications, launcher, OSD, lockscreen via `shell.lock.toml`), Hyprland borders & share picker, GTK/GNOME (`Yaru-red` icons), `gum`, `fcitx5`
- **Terminals**: Alacritty, Kitty, Ghostty, Foot, and tmux
- **Editors & IDEs**: VS Code / VSCodium / Cursor (auto-generated local theme), Neovim (`aether.nvim`), Helix, Obsidian, and **Zed** (`zed.json`)
- **AI & Dev Tools**: Claude Code, OpenCode, Pi, Hermes, T3 Code, Hunk
- **Browsers**: Chromium, Google Chrome, Microsoft Edge, Brave
- **System & Hardware**: `btop`, **`bottom` / `btm`** (`bottom.toml`), RGB keyboards (`keyboard.rgb` for ASUS ROG / Framework 16)

## Preview

![preview](preview.png)

## Wallpapers & Intro Videos

- `backgrounds/01-crimson-fuji.jpg` (+ `backgrounds/intros/01-crimson-fuji.mp4`)
- `backgrounds/02-crimson-torii.jpg` (+ `backgrounds/intros/02-crimson-torii.mp4`)

Silent 1080p H.264 intro videos (`backgrounds/intros/*.mp4`, ~3.5s, 30fps) are included for each wallpaper, fading in from `#fafafa` with a subtle zoom-out that settles on the final still frame.

![01-crimson-fuji](backgrounds/01-crimson-fuji.jpg)
![02-crimson-torii](backgrounds/02-crimson-torii.jpg)

---

## Development

To regenerate `shell.lock.toml`, `bottom.toml`, `zed.json`, and `keyboard.rgb` after editing `colors.toml`, or run theme checks:

```bash
python3 generate.py
bash scripts/check.sh
```
