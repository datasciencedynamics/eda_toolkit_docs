from docutils import nodes
from docutils.parsers.rst import roles

# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "EDA Toolkit"
copyright = "2024-2026, Leon Shpaner, Oscar Gil"
author = "Leonid Shpaner, Oscar Gil"
release = "0.0.31"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.autodoc",
    "sphinx_copybutton",
    "sphinx.ext.todo",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
    "sphinx.ext.mathjax",
    "sphinx_multiversion",
    # "sphinxcontrib.bibtex",
]

smv_tag_whitelist = r"^v0\.0\.(1[6-9]|2[0-9]|3[0-9])$"
smv_branch_whitelist = r"^main$"  # Whitelist the main branch

# Add this line to specify the bibliography file
# bibtex_bibfiles = ["references.bib"]

extensions.append("sphinx.ext.intersphinx")
intersphinx_mapping = {
    "python": ("https://docs.python.org/3/", None),
    "numpy": ("https://numpy.org/doc/stable/", None),
}

copybutton_prompt_text = r">|\$ "
copybutton_prompt_is_regexp = True


templates_path = ["_templates"]
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_rtd_theme"

# Show the EDA Toolkit logo at the top of the sidebar in place of the title text
html_logo = "../assets/eda_toolkit_logo_sidebar.svg"
html_theme_options = {
    "logo_only": True,
}

# If your documentation is served from a subdirectory, set this to the subdirectory path
html_show_sourcelink = False

html_context = {
    "display_github": False,
    "github_user": "your_username",
    "github_repo": "your_repository",
    "github_version": "main/docs/",
    "current_version": "v1.0",
    "versions": [
        ("v1.0", "/en/v1.0/"),
        ("v0.9", "/en/v0.9/"),
        ("latest", "/en/latest/"),
    ],
}

html_css_files = [
    "custom.css",
    "custom.js",
]


def setup(app):
    app.add_css_file("custom.css")
    app.add_js_file("custom.js")


def bold_literal_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    # Creating a strong (bold) node that contains a literal node
    node = nodes.strong()
    literal_node = nodes.literal(text, text, classes=["bold-literal"])
    node += literal_node
    return [node], []


roles.register_canonical_role("bold-literal", bold_literal_role)
