# Releasing Fastix

## Preconditions

- Push access to `main`
- GitHub repository secret `PYPI_API_TOKEN` configured
- PyPI project ownership for `fastix`

## Release Steps

1. Update the version in [pyproject.toml](pyproject.toml).
2. Update the version in [src/fastix/__init__.py](src/fastix/__init__.py).
3. Add release notes to [CHANGELOG.md](CHANGELOG.md).
4. Run the local verification steps:

```bash
pytest -q
python -m build
python -m twine check dist/*
```

5. Commit the release changes.
6. Push `main`.
7. Create and push a version tag:

```bash
git tag v0.2.1
git push origin v0.2.1
```

8. Confirm the GitHub Actions `Publish` workflow succeeds.
9. Verify the new version appears on PyPI and that the repository links resolve correctly.

## Optional Local Publish

If GitHub Actions is unavailable, publish manually:

```bash
python -m build
python -m twine upload dist/*
```
