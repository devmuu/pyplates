#!/usr/bin/env python

# ==============================================================================
# Program:       pyplates
# Description:   Generate files using jinja templates
# Software/Tool: python(3.13.2)/jinja2/toml
# ==============================================================================
"""
Usage:
Choose correct template and scheme to generate output file
"""

import os
import argparse

from hashlib import md5
from jinja2 import FileSystemLoader
from jinja2 import Environment

import toml

# set environment variables.
HOME_DIR = os.getenv('HOME')

# jinja config
loader = FileSystemLoader('templates')
env = Environment(loader=loader)

# create arg parsers.
parser = argparse.ArgumentParser(
    description='Make files from jinja templates.'
)
parser.add_argument(
    '-t',
    '--template',
    type=str,
    metavar='template',
    dest='f_template',
    help='Choose one from templates folder',
)
parser.add_argument(
    '-d', '--data',
    type=str,
    default='bases/colors.toml',
    metavar='toml-data',
    dest='f_data',
    help='Choose one from data folder',
)
parser.add_argument(
    '-o',
    '--output',
    type=str,
    default=f'{HOME_DIR}/Downloads',
    metavar='output-directory',
    dest='output_dir',
    help='Default: ~/Downloads',
)
parser.add_argument(
    '-f',
    '--filename',
    type=str,
    metavar='output-file',
    dest='output_file',
    help='Output filename',
)
parser.add_argument(
    '-k',
    '--key',
    type=str,
    metavar='key value',
    dest='key_name',
    help='Type a valid key from toml file',
)
args = parser.parse_args()

# define default values and replace case empty.
if args.f_template is not None:
    if os.path.isfile(f'templates/{args.f_template}'):
        f_template = args.f_template
    else:
        print(f'{args.f_template} not exists. Using micro base.')
        f_template = 'base.micro'

if args.f_data is not None:
    f_data = args.f_data

if args.output_dir is not None:
    if os.path.isdir(args.output_dir):
        output_dir = args.output_dir
    else:
        print(f'{args.output_dir} not exists. Saving in Downloads folder.')
        output_dir = f'{HOME_DIR}/Downloads'

# save file extension.
filename, f_ext = os.path.splitext(f_template)

# define jinja template and data values.
toml_data = toml.load(f_data)
file_keys = toml_data.keys()
base_template = env.get_template(f_template)


def print_keys(keys) -> None:
    """print keys from toml file"""

    for key_name in keys:
        print(f'- {key_name}')


def generate_colorschemes() -> None:
    """generate colorschemes by template"""

    # check if -k argument passed.
    if args.key_name is not None:
        # if argument value exists in coloschemes, set a list with it.
        if args.key_name in file_keys:
            colorschemes = [args.key_name]
        # if pass a wrong key, show valid options.
        else:
            print('Colorscheme not found. Choose one above:')
            print_keys(file_keys)
            print('Pass no -k argument to render all.')
            exit()
    # if no key is passed, create all available colorschemes.
    else:
        colorschemes = file_keys

    print('Generating colorschemes...')
    print(f'Saving in {output_dir}.')

    # make colorscheme for each keyname based in toml file.
    # if -k argument is valid, colorschemes is a list,
    # otherwise is a dict with all keys in toml file.
    for key_name in colorschemes:
        toml_data[key_name]['key_name'] = key_name

        # sublime theme needs uuid.
        if f_template in ['sublime.tmTheme']:
            uuid = md5(key_name.encode('utf-8'))
            toml_data[key_name]['uuid'] = uuid.hexdigest()
        # themes using colors without number sign.
        elif f_template in ['hypr-colors.conf']:
            for key, value in toml_data[key_name].items():
                value = value.replace('#', '')
                toml_data[key_name][key] = value

        # output data with colorscheme passed in template.
        out_file = base_template.render(toml_data[key_name])

        # check if filename argument passed
        if args.output_file is not None:
            file_name = args.output_file
        else:
            # emacs theme needs insert -theme suffix.
            if f_template == "emacs-theme.el":
                file_name = f'{key_name}-theme{f_ext}'
            else:
                file_name = f'{key_name}{f_ext}'

        # save colorshceme in output directory.
        with open(f'{output_dir}/{file_name}',
                  'wt', encoding='utf-8') as f:
            f.write(out_file)
    print('Done.')


def main() -> None:
    """main"""
    generate_colorschemes()


# run only in self, not in module.
if __name__ == '__main__':
    main()
