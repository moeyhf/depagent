cd /testbed 2>/dev/null || { echo -e "no_testbed"; exit; }
pm=$(grep -oE '"packageManager"[[:space:]]*:[[:space:]]*"[^"]+"' package.json 2>/dev/null | sed 's/.*"\([^"]*\)"$/\1/')
npmv=$(npm -v 2>/dev/null)
pnpmv=$(COREPACK_ENABLE_NETWORK=0 pnpm -v 2>/dev/null | tail -1)
yarnv=$(COREPACK_ENABLE_NETWORK=0 yarn -v 2>/dev/null | tail -1)
ign=$(npm config get ignore-scripts 2>/dev/null)
cfg=$(grep -lE 'ignore-scripts|allow-scripts|allowScripts|onlyBuiltDependencies|ignoredBuiltDependencies|neverBuiltDependencies|enableScripts' .npmrc package.json pnpm-workspace.yaml .yarnrc.yml 2>/dev/null | tr '\n' ',')
lock=$(ls package-lock.json pnpm-lock.yaml yarn.lock 2>/dev/null | tr '\n' ',')
echo -e "$(node -v 2>/dev/null)\t$npmv\t$pnpmv\t$yarnv\t$pm\t$ign\t$cfg\t$lock"
