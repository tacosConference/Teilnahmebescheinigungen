from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from jinja2 import Environment, PackageLoader, select_autoescape, Template


_env = Environment(
    loader=PackageLoader("teilnahmebescheinigungen"), autoescape=select_autoescape()
)

templates_dir = (
    Path(__file__).parent.parent / "templates"
)  # TODO Do we need this path and is it correct?


def get_template(template_name: str) -> Template:
    """
    Load the template with the given name from the built-in collection.
    This is done using a jinja2.Environment for the
    `teilnahmebescheinigungen` package (it will look in its `./template` subdirectory).
    """
    return _env.get_template(f"{template_name}.html")


def fill_template(template: Template, **variables: Any) -> str:
    """
    Fill the given, loaded Jinja template with the given variables.

    Provides locale and current datetime as additional parameters.
    """
    return template.render(now=datetime.now(tz=UTC).isoformat(), **variables)


def get_and_fill_template(template_name: str, **variables: Any) -> str:
    """
    Shorthand for: fill_template(get_template(template_name), **variables)
    """
    return fill_template(get_template(template_name), **variables)
