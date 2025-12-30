[![License](https://img.shields.io/badge/Licence-MIT-green.svg)](LICENSE.md)

# Pyplates

## Description

This software creates a document based in jinja templates.

Data are placed in bases in `toml` format.

The files generated are saved in `~/Downloads` directory for default.
See documentation `python main.py -h` to  change default values.

## Requirements

- python ~> 3.10.0
- toml ~> 0.10.2
- jinja2 ~> 3.1.3

## Usage

- Using main.py file.

```{bash}
python main.py <args>
```

- Using Makefile.

```{bash}
make <template>
```

## Examples

- Generate all colorschemes for base.micro template.

```{bash}
python main.py -t base.micro -o ~/.config/micro/colorschemes
```

- Generate ubuntu colorscheme for base.micro template.

```{bash}
python main.py -t base.micro -k ubuntu -o ~/.config/micro/colorschemes
```

- Generate Xresource file with colorschemes.

```{bash}
python main.py -t Xresources -k ubuntu -o ~/.Xresources
```

- Using Makefile to generate all colorschemes for micro and kitty.

```{bash}
make micro kitty
```

