import json
from argparse import ArgumentParser
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined


def md_cell(value):
    text = "" if value is None else str(value)
    return text.replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def md_join(values, separator=" "):
    return separator.join(md_cell(value) for value in values)


def json_dump(value):
    return json.dumps(value, ensure_ascii=False)


parser = ArgumentParser(description="Render a Jinja markdown template with JSON data.")
parser.add_argument("template", help="Template path, such as templates/email-list.md.j2")
parser.add_argument("data", help="JSON data path")
parser.add_argument("-o", "--output", help="Output markdown path. Defaults to stdout.")
args = parser.parse_args()

template_path = Path(args.template).resolve()
with Path(args.data).open(encoding="utf-8") as f:
    data = json.load(f)

env = Environment(
    loader=FileSystemLoader(str(template_path.parent)),
    undefined=StrictUndefined,
    autoescape=False,
    keep_trailing_newline=True,
    lstrip_blocks=True,
    trim_blocks=True,
)
env.filters["md_cell"] = md_cell
env.filters["md_join"] = md_join
env.filters["json_dump"] = json_dump
rendered = env.get_template(template_path.name).render(**data)

if args.output:
    Path(args.output).write_text(rendered, encoding="utf-8")
else:
    print(rendered, end="")
