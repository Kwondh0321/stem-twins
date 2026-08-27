# stem-twins

[한국어](README.md)

Find filenames whose normalized stems are likely variants of each other.

A small, dependency-free Python command-line tool that does one job well:
**find filename variants**.

## Highlights

- Focused CLI with predictable text output
- Python standard library only at runtime
- Importable core functions for reuse in scripts
- Unit tests and GitHub Actions CI

## Requirements

Python 3.11 or newer.

## Install

~~~bash
git clone https://github.com/Kwondh0321/stem-twins.git
cd stem-twins
python -m pip install .
~~~

For an isolated command-line installation, pipx install . also works.

## Quick start

~~~bash
stem-twins .
~~~

Run stem-twins --help for every option.

## Development

~~~bash
python -m unittest discover -s tests -v
python stem_twins.py --help
~~~

## Scope

This repository intentionally stays small. It favors transparent behavior,
standard formats, and composability with shell pipelines over a large
dependency tree or an interactive interface.

## License

MIT
