# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`golgi` is the KI trauma research group's Finder package (upstream at
`h9.gitlab.ki.se/530950/lapidus-trauma/eukaryote/golgi`, one project of the `eukaryote` subgroup, where each of the
group's packages has a project of its own, named after a part of the cell), imported as `golgi`. Made on 2026-10-19
from GitLab's empty project.

Installed on a Mac, it puts Server Monitor's location in Finder's sidebar (the server's shared folder and the group's
SharePoint folders): the location is the app's own (cytoplasm's `finderbridge.swift` and `extension.swift`), which
the app adds only while golgi is installed (cytoplasm's `main.swift`, `placeFinder`, asking `chaperone.py installed
golgi` every minute). golgi has no code of its own yet: `__init__.py` gives only `__version__`.

Like the group's other packages it is installed from GitLab at its latest signed commit (nucleus's
`server/_packages.py`, chaperone), given to a user by an admin with a deploy token of their own; every push to `main`
is a release (`../commit-push-release.command`, which raises the version in `pyproject.toml`).

## Commands

- Install for development: `pip install -e . --config-settings editable_mode=compat` (Python >= 3.10).
- Tests: `python3 -m unittest discover -s tests -t .` from the repository's folder (stdlib `unittest`).

## Conventions

- Comments and docstrings are written in plain explanatory prose.
- Standard library only unless a dependency is really needed.
- Data files (`*.csv`, `*.enc`, etc.) never belong in the repository. Sandbox notes for this machine: prefix git
  commands with `GIT_CONFIG_GLOBAL=/dev/null`.
