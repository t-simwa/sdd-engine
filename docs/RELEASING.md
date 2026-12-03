# Releasing

1. Update `CHANGELOG.md` under the new version.
2. Bump `version` in `pyproject.toml` and `src/sdd_engine/__init__.py`.
3. Run `./scripts/gate.ps1`.
4. Commit `chore(release): vX.Y.Z`.
5. Tag: `git tag -a vX.Y.Z -m "vX.Y.Z"` and push the tag.
6. CI builds the wheel/sdist and publishes via PyPI trusted publishing.

The release workflow separates build and publish jobs and uses OIDC; no API tokens are stored.
