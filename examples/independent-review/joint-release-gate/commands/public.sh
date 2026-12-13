#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")/.."
pubrev=a85a36c4f204caa9eeb678a6eb1d23f52400e11b
export TMPDIR="$PWD/tmp"
mkdir public-tree
git ls-remote https://github.com/susuky/ai-discoverability.git refs/heads/main | tee actual/public/remote-after.txt
curl -fsSL --max-time 80 "https://codeload.github.com/susuky/ai-discoverability/tar.gz/$pubrev" | tar -xz --strip-components=1 -C public-tree
find clean-install/.agents/skills/ai-discoverability -type f | sort | tee actual/public/installed.txt
diff -qr public-tree/skills/ai-discoverability clean-install/.agents/skills/ai-discoverability | tee actual/public/package.diff
printf 'Package comparison exit %s\n' "$?" | tee actual/public/package-result.txt
