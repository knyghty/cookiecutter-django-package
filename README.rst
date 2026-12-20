===========================
cookiecutter-django-package
===========================

A minimalist Cookiecutter template for creating a Django reusable app.

The aim is to to the boring stuff you need for almost every package,
without making any assumptions about what you're building.


Usage
=====

1. `Install Cookiecutter`_ and `uv`_.
2. Run ``cookiecutter gh:knyghty/cookiecutter-django-package``.

A post-generation hook runs ``uv lock``, so the project starts with a lockfile.

What this does
==============

This template has an opinionated setup. It includes the following:

* ``pyproject.toml`` for configuration, with a uv ``dev`` dependency group.
* A GitHub actions workflow that:
  * Runs prek and ty.
  * Runs the tests with pytest across supported Python and Django versions.
  * Requires 100% coverage, combined across the test matrix.
  * Publishes to PyPI using Trusted Publisher Management.
* Ruff for linting and formatting, run with prek.
* Dependabot configuration for GitHub Actions, uv and hooks, with auto-merge.
  Allow auto-merge and require the ``lint`` and ``checks`` status checks on the
  default branch, or nothing merges.
* A workflow that pushes the fixes updated hooks make to their pull request.
  Add ``AUTOMATION_TOKEN`` as a Dependabot secret with contents write, or approve
  the CI run on each fix commit yourself.
* Actions pinned by commit SHA.
* A working test setup.
* An empty Django app.

What this doesn't do
====================

* There's no documentation. Most projects can get away with a README until they grow.
* However, I'd welcome a PR adding optional Sphinx / readthedocs support.
* There's no changelog or version management support. I just change the version in
  ``pyproject.toml`` and commit it and make a GitHub release using their generated
  release notes, which is good enough for me.
* There isn't (yet) much configuration, if for example you want to use a different
  license or test on multiple databases. While this is a minimalist template I made
  for my own projects, I would welcome PRs for more (useful) configuration options.

Notes
=====

You only need the ``apps.py`` if you're adding models, templates, static, template tags,
or something else that Django needs in an app for auto-discovery. If you don't do
any of these things, it can be removed, and it should also be removed from
``INSTALLED_APPS`` in ``tests/settings.py``.

.. _Install Cookiecutter: https://cookiecutter.readthedocs.io/en/stable/installation.html
.. _uv: https://docs.astral.sh/uv/getting-started/installation/
