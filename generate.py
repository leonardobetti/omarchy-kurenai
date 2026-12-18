#!/usr/bin/env python3
"""
Kurenai Theme Generator
Reads colors.toml and generates shell.lock.toml, bottom.toml, zed.json, and keyboard.rgb
"""

import json
import tomllib


def load_colors():
    """Load colors from colors.toml"""
    with open("colors.toml", "rb") as f:
        return tomllib.load(f)


def generate_bottom_config(colors):
    """
    Generate bottom.toml with Kurenai colors.
    Uses btm 0.15+ nested schema from https://bottom.pages.dev/stable/configuration/config-file/styling/
    """
    config = f"""# Kurenai theme for bottom (btm 0.15+)
# Generated from colors.toml
# Schema: https://bottom.pages.dev/stable/configuration/config-file/styling/

[styles.widgets]
border_colour = "{colors['muted']}"
selected_border_colour = "{colors['accent']}"
widget_title = {{ colour = "{colors['accent']}" }}
text = {{ colour = "{colors['foreground']}" }}
selected_text = {{ colour = "{colors['background']}", bg_colour = "{colors['bright_cyan']}" }}
disabled_text = {{ colour = "{colors['dark_foreground']}" }}

[styles.cpu]
all_entry_colour = "{colors['bright_cyan']}"
avg_entry_colour = "{colors['accent']}"
cpu_core_colours = [
    "{colors['bright_cyan']}",
    "{colors['bright_magenta']}",
    "{colors['accent']}",
    "{colors['bright_yellow']}",
    "{colors['bright_green']}",
    "{colors['magenta']}",
    "{colors['cyan']}",
    "{colors['blue']}"
]

[styles.memory]
ram_colour = "{colors['bright_green']}"
swap_colour = "{colors['magenta']}"
arc_colour = "{colors['bright_blue']}"
gpu_colours = [
    "{colors['bright_magenta']}",
    "{colors['bright_cyan']}",
    "{colors['accent']}"
]

[styles.network]
rx_colour = "{colors['bright_green']}"
tx_colour = "{colors['bright_magenta']}"
rx_total_colour = "{colors['cyan']}"
tx_total_colour = "{colors['magenta']}"

[styles.battery]
high_battery_colour = "{colors['bright_green']}"
medium_battery_colour = "{colors['bright_yellow']}"
low_battery_colour = "{colors['red']}"

[styles.tables]
headers = {{ colour = "{colors['bright_cyan']}" }}

[styles.graphs]
graph_colour = "{colors['foreground']}"
legend_text = {{ colour = "{colors['foreground']}" }}
"""
    with open("bottom.toml", "w") as f:
        f.write(config)


def generate_zed_theme(colors):
    """Generate zed.json with Kurenai colors"""
    theme = {
        "$schema": "https://zed.dev/schema/themes/v0.2.0.json",
        "name": "Kurenai",
        "author": "Leonardo Betti",
        "themes": [
            {
                "name": "Kurenai",
                "appearance": "light",
                "style": {
                    "border": colors["muted"],
                    "border.variant": colors["selection"],
                    "border.focused": colors["accent"],
                    "border.selected": colors["accent"],
                    "border.transparent": "#00000000",
                    "border.disabled": colors["dark_foreground"],
                    "elevated_surface.background": colors["lighter_background"],
                    "surface.background": colors["background"],
                    "background": colors["dark_background"],
                    "element.background": colors["lighter_background"],
                    "element.hover": colors["selection"],
                    "element.active": colors["selection"],
                    "element.selected": colors["selection"],
                    "element.disabled": colors["dark_background"],
                    "drop_target.background": colors["selection"],
                    "ghost_element.background": None,
                    "ghost_element.hover": colors["selection"],
                    "ghost_element.active": colors["selection"],
                    "ghost_element.selected": colors["selection"],
                    "ghost_element.disabled": colors["dark_background"],
                    "text": colors["foreground"],
                    "text.muted": colors["muted"],
                    "text.placeholder": colors["dark_foreground"],
                    "text.disabled": colors["dark_foreground"],
                    "text.accent": colors["accent"],
                    "icon": colors["foreground"],
                    "icon.muted": colors["muted"],
                    "icon.disabled": colors["dark_foreground"],
                    "icon.placeholder": colors["dark_foreground"],
                    "icon.accent": colors["accent"],
                    "status_bar.background": colors["background"],
                    "title_bar.background": colors["background"],
                    "toolbar.background": colors["background"],
                    "tab_bar.background": colors["background"],
                    "tab.inactive_background": colors["background"],
                    "tab.active_background": colors["lighter_background"],
                    "search.match_background": colors["yellow"] + "44",
                    "panel.background": colors["background"],
                    "panel.focused_border": colors["accent"],
                    "pane.focused_border": colors["accent"],
                    "scrollbar.thumb.background": colors["muted"] + "44",
                    "scrollbar.thumb.hover_background": colors["muted"] + "88",
                    "scrollbar.thumb.border": "#00000000",
                    "scrollbar.track.background": "#00000000",
                    "scrollbar.track.border": "#00000000",
                    "editor.foreground": colors["foreground"],
                    "editor.background": colors["background"],
                    "editor.gutter.background": colors["background"],
                    "editor.subheader.background": colors["lighter_background"],
                    "editor.active_line.background": colors["lighter_background"],
                    "editor.highlighted_line.background": colors["selection"],
                    "editor.line_number": colors["muted"],
                    "editor.active_line_number": colors["yellow"],
                    "editor.invisible": colors["dark_foreground"],
                    "editor.wrap_guide": colors["dark_foreground"],
                    "editor.active_wrap_guide": colors["muted"],
                    "editor.document_highlight.read_background": colors["selection"],
                    "editor.document_highlight.write_background": colors["selection"],
                    "terminal.background": colors["background"],
                    "terminal.foreground": colors["foreground"],
                    "terminal.bright_foreground": colors["bright_foreground"],
                    "terminal.dim_foreground": colors["muted"],
                    "terminal.ansi.black": colors["background"],
                    "terminal.ansi.red": colors["red"],
                    "terminal.ansi.green": colors["green"],
                    "terminal.ansi.yellow": colors["yellow"],
                    "terminal.ansi.blue": colors["blue"],
                    "terminal.ansi.magenta": colors["magenta"],
                    "terminal.ansi.cyan": colors["cyan"],
                    "terminal.ansi.white": colors["foreground"],
                    "terminal.ansi.bright_black": colors["muted"],
                    "terminal.ansi.bright_red": colors["bright_red"],
                    "terminal.ansi.bright_green": colors["bright_green"],
                    "terminal.ansi.bright_yellow": colors["bright_yellow"],
                    "terminal.ansi.bright_blue": colors["bright_blue"],
                    "terminal.ansi.bright_magenta": colors["bright_magenta"],
                    "terminal.ansi.bright_cyan": colors["bright_cyan"],
                    "terminal.ansi.bright_white": colors["bright_foreground"],
                    "link_text.hover": colors["accent"],
                    "conflict": colors["red"],
                    "conflict.background": colors["red"] + "22",
                    "conflict.border": colors["red"],
                    "created": colors["green"],
                    "created.background": colors["green"] + "22",
                    "created.border": colors["green"],
                    "deleted": colors["red"],
                    "deleted.background": colors["red"] + "22",
                    "deleted.border": colors["red"],
                    "error": colors["red"],
                    "error.background": colors["red"] + "22",
                    "error.border": colors["red"],
                    "hidden": colors["dark_foreground"],
                    "hidden.background": colors["background"],
                    "hidden.border": colors["muted"],
                    "hint": colors["muted"],
                    "hint.background": colors["muted"] + "22",
                    "hint.border": colors["muted"],
                    "ignored": colors["dark_foreground"],
                    "ignored.background": colors["background"],
                    "ignored.border": colors["dark_foreground"],
                    "info": colors["bright_blue"],
                    "info.background": colors["bright_blue"] + "22",
                    "info.border": colors["bright_blue"],
                    "modified": colors["yellow"],
                    "modified.background": colors["yellow"] + "22",
                    "modified.border": colors["yellow"],
                    "predictive": colors["muted"],
                    "predictive.background": colors["background"],
                    "predictive.border": colors["muted"],
                    "renamed": colors["bright_cyan"],
                    "renamed.background": colors["bright_cyan"] + "22",
                    "renamed.border": colors["bright_cyan"],
                    "success": colors["green"],
                    "success.background": colors["green"] + "22",
                    "success.border": colors["green"],
                    "unreachable": colors["dark_foreground"],
                    "unreachable.background": colors["background"],
                    "unreachable.border": colors["dark_foreground"],
                    "warning": colors["yellow"],
                    "warning.background": colors["yellow"] + "22",
                    "warning.border": colors["yellow"],
                    "players": [
                        {
                            "cursor": colors["accent"],
                            "background": colors["accent"],
                            "selection": colors["accent"] + "33"
                        },
                        {
                            "cursor": colors["bright_magenta"],
                            "background": colors["bright_magenta"],
                            "selection": colors["bright_magenta"] + "33"
                        },
                        {
                            "cursor": colors["bright_yellow"],
                            "background": colors["bright_yellow"],
                            "selection": colors["bright_yellow"] + "33"
                        },
                        {
                            "cursor": colors["bright_cyan"],
                            "background": colors["bright_cyan"],
                            "selection": colors["bright_cyan"] + "33"
                        }
                    ],
                    "syntax": {
                        "attribute": {"color": colors["yellow"]},
                        "boolean": {"color": colors["yellow"]},
                        "comment": {"color": colors["muted"]},
                        "comment.doc": {"color": colors["muted"]},
                        "constant": {"color": colors["magenta"]},
                        "constructor": {"color": colors["bright_cyan"]},
                        "embedded": {"color": colors["foreground"]},
                        "emphasis": {"color": colors["magenta"]},
                        "emphasis.strong": {"color": colors["magenta"], "font_weight": 700},
                        "enum": {"color": colors["yellow"]},
                        "function": {"color": colors["accent"]},
                        "hint": {"color": colors["muted"]},
                        "keyword": {"color": colors["magenta"]},
                        "label": {"color": colors["yellow"]},
                        "link_text": {"color": colors["accent"]},
                        "link_uri": {"color": colors["bright_cyan"]},
                        "number": {"color": colors["red"]},
                        "operator": {"color": colors["blue"]},
                        "predictive": {"color": colors["muted"]},
                        "preproc": {"color": colors["magenta"]},
                        "primary": {"color": colors["foreground"]},
                        "property": {"color": colors["bright_cyan"]},
                        "punctuation": {"color": colors["blue"]},
                        "punctuation.bracket": {"color": colors["blue"]},
                        "punctuation.delimiter": {"color": colors["blue"]},
                        "punctuation.list_marker": {"color": colors["blue"]},
                        "punctuation.special": {"color": colors["magenta"]},
                        "string": {"color": colors["yellow"]},
                        "string.escape": {"color": colors["yellow"]},
                        "string.regex": {"color": colors["yellow"]},
                        "string.special": {"color": colors["yellow"]},
                        "string.special.symbol": {"color": colors["yellow"]},
                        "tag": {"color": colors["accent"]},
                        "text.literal": {"color": colors["yellow"]},
                        "title": {"color": colors["accent"]},
                        "type": {"color": colors["yellow"]},
                        "variable": {"color": colors["foreground"]},
                        "variable.special": {"color": colors["magenta"]},
                        "variant": {"color": colors["yellow"]}
                    }
                }
            }
        ]
    }

    with open("zed.json", "w") as f:
        json.dump(theme, f, indent=2)
        f.write("\n")


def generate_shell_lock(colors):
    """Generate shell.lock.toml with Quickshell lock/shell colours"""
    config = f"""text             = "{colors['foreground']}"
placeholder      = "{colors['foreground']}"
text-error       = "{colors['foreground']}"
border           = "{colors['foreground']}"
border-active    = "{colors['foreground']}"
border-error     = "{colors['foreground']}"
"""
    with open("shell.lock.toml", "w") as f:
        f.write(config)


def generate_keyboard_rgb(colors):
    """Generate keyboard.rgb with accent color"""
    with open("keyboard.rgb", "w") as f:
        f.write(colors["accent"])


def main():
    """Main generator function"""
    colors = load_colors()
    generate_shell_lock(colors)
    generate_bottom_config(colors)
    generate_zed_theme(colors)
    generate_keyboard_rgb(colors)
    print("Generated shell.lock.toml, bottom.toml, zed.json, and keyboard.rgb")


if __name__ == "__main__":
    main()
