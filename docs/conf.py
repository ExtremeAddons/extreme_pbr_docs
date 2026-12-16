# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html


# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

from datetime import date


project = 'Extreme PBR'
copyright = f'{date.today().year}, Extreme Addons - VAT: IT03746390123'
author = 'Andrew_D'
release = '4.2.106'

import os, sys

sys.path.insert(0, os.path.abspath('../../..'))

# Inseriamo il percorso al file conf.py:
sys.path.append(os.path.relpath(os.path.dirname(__file__)))

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

from convert_json_updates_to_rst import update_changelog
from create_material_list import generate_exa_libraries_page, make_material_list
from replace_youtube_iframes import replace_youtube_iframes

update_changelog()
replace_youtube_iframes()
# generate_exa_libraries_page()
make_material_list()


extensions = ['sphinx_rtd_theme']

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_rtd_theme"

os.path.join(os.path.relpath(os.path.dirname(__file__)), "docs", "_static", "_images", "logos",
             "exa_logo_orange_512.png")

html_theme_path = ["_themes", ]
html_static_path = ['_static']

html_favicon = "extreme_addons_red_32.ico"

html_css_files = [
    'css/custom.css',
                  ]


html_theme_options = {
    "display_version": True
}
