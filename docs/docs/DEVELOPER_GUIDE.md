# Developer Notes

## Local Development

```sh
git clone https://github.com/kyleking/tlr.git
cd tlr
uv sync --all-extras

# See the available tasks
uv run calcipy
# Or use the local `run` file, which can extend calcipy
./run

# Run the default task list (lint, auto-format, test coverage, etc.)
./run main

# Make code changes and run specific tasks as needed:
./run lint.fix test
```

Write `docs/docs/CODE_TAG_SUMMARY.md` (gitignored, built by the docs workflow) with `./run tags`.

### Maintenance

Upgrade dependencies with:

```sh
uv lock --upgrade
uv sync --all-extras
```

## Publishing

A pushed tag triggers a GitHub Actions publish to PyPI through Trusted Publishing.

The maintainer works trunk-based on `main` and releases from a local checkout, so a push alone publishes nothing. Contributors other than the maintainer fork the repository and open a pull request.

```sh
./run release              # bump the version, tag, and write the changelog
./run release --suffix=rc  # For pre-releases

git commit -am "docs: update changelog"
git push --follow-tags     # publishes, because the tag triggers the workflow
```

`./run release` never pushes. The changelog has to follow the tag to cover it, so it is left uncommitted for you to review.

### Initial Setup

One-time setup to enable PyPI Trusted Publishing:

**Configure GitHub Environments**

Repository Settings → Environments:
- Create `testpypi` environment (no protection rules)
- Create `pypi` environment with "Required reviewers" enabled

**Register Trusted Publishers**

PyPI: https://pypi.org/manage/project/tlr/settings/publishing/
- Owner: `kyleking`
- Repository: `tlr`
- Workflow: `publish.yml`
- Environment: `pypi`
    - Or environment `testpypi` (for [TestPyPI](https://test.pypi.org/manage/account/publishing))

### Manual Publishing

To publish by hand:

```sh
export UV_PUBLISH_TOKEN=pypi-...
uv build
uv publish
```

## Current Status

<!-- {cts} COVERAGE -->

| File                               | Statements | Missing | Excluded | Coverage |
|------------------------------------|-----------:|--------:|---------:|---------:|
| `tlr/__init__.py`                  | 4          | 0       | 0        | 100.0%   |
| `tlr/__main__.py`                  | 17         | 5       | 0        | 66.7%    |
| `tlr/_runtime_type_check_setup.py` | 13         | 0       | 37       | 100.0%   |
| `tlr/cli.py`                       | 32         | 0       | 0        | 100.0%   |
| `tlr/config.py`                    | 184        | 13      | 0        | 89.9%    |
| `tlr/domain/__init__.py`           | 0          | 0       | 0        | 100.0%   |
| `tlr/domain/backlog.py`            | 56         | 1       | 0        | 96.8%    |
| `tlr/domain/capacity.py`           | 43         | 0       | 0        | 100.0%   |
| `tlr/domain/triage.py`             | 72         | 2       | 0        | 95.3%    |
| `tlr/http.py`                      | 61         | 3       | 0        | 94.8%    |
| `tlr/imports/__init__.py`          | 0          | 0       | 0        | 100.0%   |
| `tlr/imports/snapshots.py`         | 80         | 3       | 0        | 95.0%    |
| `tlr/render/__init__.py`           | 0          | 0       | 0        | 100.0%   |
| `tlr/render/json.py`               | 15         | 0       | 0        | 100.0%   |
| `tlr/render/markdown.py`           | 22         | 1       | 0        | 92.9%    |
| `tlr/secrets.py`                   | 46         | 0       | 1        | 100.0%   |
| `tlr/services.py`                  | 173        | 49      | 0        | 68.4%    |
| `tlr/sources/__init__.py`          | 0          | 0       | 0        | 100.0%   |
| `tlr/sources/linear.py`            | 115        | 0       | 0        | 100.0%   |
| `tlr/sources/pylon.py`             | 139        | 2       | 0        | 96.3%    |
| `tlr/store.py`                     | 241        | 12      | 0        | 92.2%    |
| **Totals**                         | 1313       | 91      | 38       | 90.9%    |

Generated on: 2026-09-02

<!-- {cte} -->
