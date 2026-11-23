#!/usr/bin/env bash
# Builds build/cepalesstfc-<version>.jar (NeoForge mod)
# Version comes from src/META-INF/neoforge.mods.toml.
set -euo pipefail

cd "$(dirname "$0")/.."
version=$(sed -n 's/^[[:space:]]*version[[:space:]]*=[[:space:]]*"\(.*\)"/\1/p' src/META-INF/neoforge.mods.toml | head -1)

mkdir -p build
jar="build/cepalesstfc-$version.jar"
rm -f "$jar"
(cd src && zip -qrX "../$jar" META-INF pack.mcmeta pack.png assets data)
echo "$jar rebuilt"
