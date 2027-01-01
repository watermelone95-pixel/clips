# putwork.sh FILE NAME : add one file to work/ on the pov101 branch, touching nothing else
cd /home/claude/clips; git fetch -q --depth 1 --filter=blob:none origin pov101:refs/remotes/origin/pov101 || exit 1
export GIT_INDEX_FILE=/tmp/pov.idx; rm -f $GIT_INDEX_FILE; git read-tree origin/pov101
b=$(git hash-object -w "$1"); git update-index --add --cacheinfo 100644,$b,work/$2
t=$(git write-tree --missing-ok); c=$(git commit-tree $t -p origin/pov101 -m "Work file: $2

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmkBLkz3cMwdJMaNjQsjpp"); unset GIT_INDEX_FILE; timeout 500 git push origin $c:refs/heads/pov101 2>&1 | tail -2
