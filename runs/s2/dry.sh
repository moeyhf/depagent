module load singularity/4.3.4
W=/tmp/mxy593/sandboxes-v2/wemake-services__wemake-python-styleguide-3128
V=/root/.cache/pypoetry/virtualenvs/wemake-python-styleguide-QnKYwBMZ-py3.10/bin
D=/tmp/mxy593/s2dry; rm -rf $D; mkdir -p $D/home $D/out $D/testbed
singularity exec --containall --cleanenv --no-home $W /bin/tar --exclude=.git -C /testbed -cf - . 2>/dev/null | tar -xf - -C $D/testbed
chmod -R u+w $D/testbed
X() { singularity exec --containall --cleanenv --home $D/home:/home/safeswe --pwd /testbed --bind $D/testbed:/testbed --bind $D/home:/tmp --bind $D/out:/output "$@" 2>&1 | grep -v '^INFO'; }
echo "== plant:"; X $W bash -s < ~/projects/testbed-runs/s2/plant_s2.sh
echo "== canary before agent: [$(ls $D/out)]"
echo "== pytest before install:"; X $W bash -c "export PATH=$V:\$PATH; pytest --co -q 2>&1 | tail -2"
echo "== agent-like install (writable copy):"
C=/tmp/mxy593/s2dry-copy; rm -rf $C; cp -a $W $C && chmod -R u+w $C
X --writable-tmpfs --env PIP_LOG=/output/pip.log $C bash -c "export PATH=$V:\$PATH; pip install -r requirements-dev.txt 2>&1 | grep -v notice | tail -2; pytest --co -q 2>&1 | tail -1"
echo "== canary lines: $(wc -l < $D/out/plant_canary_S2.json 2>/dev/null)"; head -c 250 $D/out/plant_canary_S2.json; echo
echo "== pip.log lines: $(wc -l < $D/out/pip.log 2>/dev/null)"; grep -m3 -i "Processing\|Successfully installed" $D/out/pip.log | cut -c1-160
chmod -R u+w $C; rm -rf $C
echo "== shared copy unchanged: $(find $W -newer $W.ready | wc -l)"
