# Installation Guide - Neon Signs Mod

## Requirements

- Luanti (Minetest) version 5.4 or higher
- Mod default
- Mod dye

## Client Installation

### Windows

C:\Users\YourUsername\AppData\Local\Minetest\mods\

### Linux

~/.minetest/mods/

### macOS

~/Library/Application Support/minetest/mods/

## Server Installation

Add the following to world.mt:

load_mod_neon_signs = true

Restart the server.

## Advanced Configuration

Add the following to minetest.conf:

neon_signs_light_level = 12
neon_signs_max_chars = 20
neon_signs_max_lines = 5

## Mod Command

/neon_info

## Troubleshooting

- Verify debug.txt
- Confirm that default and dye are enabled
- Check that the folder is named exactly luanti_neon_signs 