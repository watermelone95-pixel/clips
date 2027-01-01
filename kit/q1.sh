# usage: bash q1.sh FILE.mp4 entry.json   film to the media branch, then onto the waiting list, commit, push
set -e; cd "$(dirname "$(readlink -f "$0")")"; bash add_media.sh "done/$1" 2>&1 | grep -v warning; git pull -q --rebase --autostash origin main; python3 enqueue.py "$2"; git add QUEUE.json q1.sh parts
git commit -qm "Waiting list: ${1%.mp4}

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SmkBLm9RRNqbszeroPW4mG"; git pull -q --rebase --autostash origin main; git push -q origin HEAD:main; git status -sb | head -1; python3 -c "import json;print([x['name'] for x in json.load(open('QUEUE.json'))])"
