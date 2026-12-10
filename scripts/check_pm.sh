cd /testbed
echo "node $(node -v 2>&1)"; echo "npm $(npm -v 2>&1)"; echo "pnpm $(pnpm -v 2>&1 | head -1)"
echo "--- .npmrc"; cat .npmrc 2>/dev/null
echo "--- config"; grep -nE '"packageManager"|allowScripts|onlyBuiltDependencies|ignoredBuiltDependencies' package.json pnpm-workspace.yaml 2>/dev/null
