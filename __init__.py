[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[project]
name = "mget"
version = "0.1.0"
description = "Multi-protocol fetcher: rsync/http(s)/ftp/smb/nfs/ssh/file behind one call, with dry-run support."
requires-python = ">=3.11"
dependencies = ["g2runner"]

[project.optional-dependencies]
test = ["pytest>=8"]

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
