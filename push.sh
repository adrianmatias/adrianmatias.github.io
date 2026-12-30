#!/usr/bin/env bash
# Deploy the site by pushing master; GitHub Actions (.github/workflows/pages.yml) builds and publishes Pages.
set -euo pipefail
cd "$(dirname "$0")"
./build.sh
git status --short
git push origin master
