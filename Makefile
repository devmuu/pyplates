# ==============================================================================
# Program:       Makefile
# Description:   targets to use pyplates script
# ==============================================================================

main = main.py
pyplates = @python $(main)
dotfiles = $(HOME)/dotfiles
stow = stow -d $(HOME)/dotfiles --no-folding -R

targets := alacrity emacs hyprland kitty
targets += micro nvim sublime sway waybar

alacritty-tpl = alacritty.yaml
alacritty-dir = $(HOME)/.config/alacritty/colorschemes

emacs-tpl = emacs-theme.el
emacs-dir = $(dotfiles)/emacs/.emacs.d/colorschemes

gnome-text-editor-tpl = gedit.xml
gnome-text-editor-dir = $(HOME)/.local/share/gtksourceview-5/styles

gedit-tpl = gedit.xml
gedit-dir = $(dotfiles)/themes/.local/share/gedit/styles

hyprland-tpl = hypr-colors.conf
hyprland-dir = $(dotfiles)/hyprland/.config/hypr/colors

kitty-tpl = kitty.conf
kitty-dir = $(HOME)/dotfiles/themes/.themes/kitty_themes

lualine-tpl = lualine.lua
lualine-dir = $(dotfiles)/nvim/.config/nvim/lua/lualine/themes

micro-tpl = base.micro
micro-dir = $(dotfiles)/micro/.config/micro/colorschemes

nvim-tpl = color.vim
nvim-dir = $(dotfiles)/nvim/.config/nvim/colors

polybar-tpl = polybar.ini
polybar-dir = $(dotfiles)/polybar/.config/polybar/colors

ptyxis-tpl = ptyxis.palette
ptyxis-dir = $(HOME)/.local/share/org.gnome.Ptyxis/palettes

starship-tpl = starship.toml
starship-dir = $(dotfiles)/starship/.config

sublime-tpl = sublime.tmTheme
sublime-dir = $(HOME)/.config/sublime-text-3/Packages

sway-tpl = sway.config
sway-dir = $(HOME)/.config/sway/sources

waybar-tpl = waybar.css
waybar-dir = $(dotfiles)/waybar/.config/waybar/themes

.PHONY: default all

default:
	$(pyplates) -h

$(targets):
	$(pyplates) -t $($@-tpl) -o $($@-dir)
	$(stow) $@

gedit:
	$(pyplates) -t $($@-tpl) -o $($@-dir)
	$(stow) themes

lualine:
	$(pyplates) -t $($@-tpl) -o $($@-dir)
	$(stow) nvim

polybar:
	$(pyplates) -t $($@-tpl) -o $($@-dir)

ptyxis:
	$(pyplates) -t $($@-tpl) -o $($@-dir)

starship:
	$(pyplates) -t $($@-tpl) -k $(color) -o $($@-dir) -f starship.toml
	$(stow) starship

all: $(targets)

.PHONY: $(targets)
