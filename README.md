##### Table of Contents

[How To Use This Template Repository](#how-to-use-this-template-repository) |
[Quick Start](#quick-start) |
[Python Version Management](#python-version-management) |
[Package Management](#package-management) |
[Pre-commit Hooks](#pre-commit-hooks)

# python-service-template

A Rescale standard template for creating Python projects.

This template is intended to be used with the Rescale Python repositories. It provides a
standard structure for Python projects, including a `pyproject.toml` file, and some base configurations and packages. We recommend using this template as a starting point for all Python projects.

**✨ Recent Migration to uv**: This template has been migrated from [poetry](https://github.com/python-poetry/poetry) to [uv](https://github.com/astral-sh/uv) for faster dependency management and improved performance.

# How To Use This Template Repository

To get started using this template for your project, you can simply click on **"Use this template"** button on the GitHub UI and then select **"Create new repository"**.
Then, follow the prompt to create a new repository off of this template.

🚨 For any feature requests and bugs, please create a [UNI ticket](https://rescale.atlassian.net/secure/CreateIssueDetails!init.jspa?pid=10007&issuetype=10004) and ping @cmecha-rescale for triaging.

## Beware of Python Version Misconfiguration

If your target project is going to have a different python version than the one specified in this repository in the `.python-version` file, you will need to update few places to make sure the integrity of the project is not compromised.

1. `python-version: "3.XX"` in the [.github/workflows/actions/setup-composite/action.yaml](.github/workflows/actions/setup-composite/action.yaml) file.
2. Dockerfile's `FROM python:3.XX` line.
3. [.python-version](.python-version) file.
4. [pyproject.toml](pyproject.toml) file's `requires-python` field.

## To Use This Template For An Existing Project

Download the repository as a zip file, then copy over the portions of it you want in the other project. Ideally, commit with a message like "Conform to rescale/python-service-template template".

# Quick Start

After creating a new repository off of this template, you can follow the steps below to get started.

1. If you prefer another Python version, `.python-version` file can be updated to reflect the preferred Python version.
    Otherwise, you can run `pyenv local | xargs pyenv install` to install the recommended version mentioned in `.python-version`
    (see [Python Version Management](#python-version-management) section for more information).
2. Create and activate a virtual environment with `uv venv` and `source .venv/bin/activate` (see [Package Management](#package-management) section for more information).
3. After creating and activating your virtual environment, you can install the dependencies with `uv sync`.
4. Install the pre-commit hooks with `pre-commit install` (see [Pre-commit Hooks](#pre-commit-hooks) section for more information).
5. Update the `README.md` file with your new project information.
6. Update the `[project]` section of `pyproject.toml` file with your new project information.

# Python Version Management

We use `pyenv` to manage Python versions. This is a tool that allows you to install and manage multiple versions of Python on your machine. It is similar to `nvm` for Node.js. and `rbenv` for Ruby.

# Package Management

We use `uv` to manage Python packages and virtual environments. `uv` is a fast Python package installer and resolver written in Rust, designed to be a drop-in replacement for `pip` and `pip-tools`. It provides excellent performance and reliable dependency resolution.

`uv` creates virtual environments within the project directory by default when using `uv venv`, which helps keep dependencies isolated and project-specific.

## Project Python Version

As of now, we have updated this project to use Python 3.13.3, providing access to the latest Python features and improvements.

Assuming that you have `pyenv` installed, you can install the latest version of Python recommended in `.python-version` file, by running the following command:

```bash
pyenv local | xargs pyenv install # reads the python version from .python-version file and pipe it to `pyenv install`
```

## Create A Virtual Environment With `uv`

- To create a virtual environment with `uv`, run:

```bash
uv venv
```

- To activate the virtual environment, run:

```bash
source .venv/bin/activate
```

- Then, to install packages in the virtual environment from the `pyproject.toml` file, run:

```bash
uv sync
```

- To install specific dependency groups (e.g., development dependencies), run:

```bash
uv sync --group dev
```

- To add a new dependency, use:

```bash
uv add package-name
```

- To add a development dependency, use:

```bash
uv add --group dev package-name
```

- You can check your virtual environment information by running:

```bash
uv info
```

## Additional uv Features

- To update the lock file with the latest dependencies:

```bash
uv lock --upgrade
```

- To run a command in the virtual environment without activating it:

```bash
uv run python your_script.py
```

- To run a specific dependency group:

```bash
uv run --group dev pytest
```

- To remove a dependency:

```bash
uv remove package-name
```

# Pre-commit Hooks

We are using pre-commit library to manage our pre-commit hooks. This library allows us to easily manage and configure our pre-commit hooks.
It also allows us to easily share our pre-commit hooks across projects.
The hooks are defined in the `.pre-commit-config.yaml` file and the hooks are run automatically when you commit your code.

## Install Pre-commit Hooks

After activating your virtual environment with `source .venv/bin/activate`, you can install the pre-commit hooks by running the following command:

```bash
pre-commit install
```

# Setup Debugging

## Help! The pre-commit hook complains about a FileNotFoundError

```
git commit -m "Conform to python-service-template standards"
[INFO] Initializing environment for https://github.com/pre-commit/pre-commit-hooks.

...

check yaml...............................................................Passed
fix end of files.........................................................Passed
trim trailing whitespace.................................................Passed
check json...............................................................Failed
- hook id: check-json
- exit code: 1

An unexpected error has occurred: FileNotFoundError: [Errno 2] No such file or directory: 'logs/pre-commit.log'
Check the log at /Users/<your username>/.cache/pre-commit/pre-commit.log
```

This can happen when you are adding the json pre-commit check to a repository with no json files. In such cases, just comment out the `check-json` block in `.pre-commit-config.yaml` (`#` to comment in YAML), then try again.

## `pre-commit` errors out with `InvalidManifestError`

If an error like following error logs was thrown by `pre-commit`:

```bash
[INFO] Stashing unstaged files to /Users/xxx/.cache/pre-commit/patch1681229717-29218.
[INFO] Restored changes from /Users/xxx/.cache/pre-commit/patch1681229717-29218.
An error has occurred: InvalidManifestError:
=====> /Users/xxx/.cache/pre-commit/repoh5c1zbp1/.pre-commit-hooks.yaml is not a file
Check the log at /Users/xxx/.cache/pre-commit/pre-commit.log
```

You can try to run `pre-commit autoupdate` to fix the issue. Then try committing your changes again.

## YAML check fails on multiple yaml configs in one file

If you have a yaml file with multiple configs separated by `---`, the check as it is will complain:

```
check yaml...............................................................Failed
- hook id: check-yaml
- exit code: 1

expected a single document in the stream
  in "myfile.yaml", line 1, column 1
but found another document
  in "myfile.yaml", line 16, column 1
```

You can fix this by adding the `--multi` argument to the yaml-check pre-commit check in `.pre-commit-config.yaml`:

```
     hooks:
       - id: check-yaml
         log_file: logs/pre-commit.log
         args: [--multi]
```

# Next Steps For This Repo

- [ ] Add Dockerfile and docker-compose.yaml files to containerize the service.
