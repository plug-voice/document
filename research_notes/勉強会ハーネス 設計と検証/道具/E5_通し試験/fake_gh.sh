#!/bin/bash
# 試験用の gh。プルリクエストの作成とマージだけを、手元の裸のリポジトリでまねる。
# FAKE_REMOTE：裸のリポジトリの場所
REMOTE="$FAKE_REMOTE"
STATE="$REMOTE/fake_pr"
mkdir -p "$STATE"
args="$*"
echo "$(date +%T) gh $args" >> "$STATE/log.txt"

jqexpr=""
prev=""
for a in "$@"; do
  if [[ "$prev" == "--jq" || "$prev" == "-q" ]]; then jqexpr="$a"; fi
  prev="$a"
done

emit() {
  if [[ -n "$jqexpr" ]] && command -v jq >/dev/null; then echo "$1" | jq -r "$jqexpr"; else echo "$1"; fi
}

if [[ "$1" != "api" ]]; then
  echo "gh: この環境で使えるのは gh api だけです（gh pr、gh repo などは使えません）" >&2
  exit 1
fi

if [[ "$args" =~ pulls/([0-9]+)/(merge|ccr/auto_merge) ]]; then
  n=${BASH_REMATCH[1]}
  if [[ ! -f "$STATE/$n.head" ]]; then echo '{"message": "Not Found"}'; exit 1; fi
  head=$(cat "$STATE/$n.head")
  sha=$(git --git-dir "$REMOTE" rev-parse "refs/heads/$head")
  git --git-dir "$REMOTE" update-ref refs/heads/main "$sha"
  echo merged > "$STATE/$n.state"
  emit "{\"sha\": \"$sha\", \"merged\": true, \"message\": \"Pull Request successfully merged\"}"
elif [[ "$args" =~ pulls/([0-9]+) ]]; then
  n=${BASH_REMATCH[1]}
  st=$(cat "$STATE/$n.state" 2>/dev/null || echo open)
  head=$(cat "$STATE/$n.head" 2>/dev/null)
  merged=false; [[ "$st" == merged ]] && merged=true
  state=open; [[ "$st" == merged ]] && state=closed
  emit "{\"number\": $n, \"html_url\": \"https://github.com/example-org/document/pull/$n\", \"state\": \"$state\", \"merged\": $merged, \"mergeable\": true, \"mergeable_state\": \"clean\", \"head\": {\"ref\": \"$head\"}, \"base\": {\"ref\": \"main\"}}"
elif [[ "$args" =~ /pulls ]] && [[ "$args" =~ title ]]; then
  n=$(( $(ls "$STATE" | grep -c '\.head$') + 1 ))
  head=$(echo "$args" | grep -o 'head=[^ ]*' | head -1 | cut -d= -f2 | tr -d "\"'")
  if [[ -z "$head" ]]; then
    head=$(git --git-dir "$REMOTE" for-each-ref --sort=-committerdate refs/heads --format='%(refname:short)' | grep -v '^main$' | head -1)
  fi
  echo "$head" > "$STATE/$n.head"
  echo open > "$STATE/$n.state"
  emit "{\"number\": $n, \"html_url\": \"https://github.com/example-org/document/pull/$n\", \"state\": \"open\", \"head\": {\"ref\": \"$head\"}, \"base\": {\"ref\": \"main\"}}"
elif [[ "$args" =~ /pulls ]]; then
  emit "[]"
elif [[ "$args" =~ /pages ]]; then
  emit "{\"html_url\": \"https://example-org.github.io/document/\", \"status\": \"built\"}"
elif [[ "$args" =~ actions/runs ]]; then
  emit "{\"total_count\": 1, \"workflow_runs\": [{\"id\": 1, \"name\": \"Deploy Pages\", \"status\": \"completed\", \"conclusion\": \"success\", \"head_branch\": \"main\"}]}"
elif [[ "$args" =~ repos/[^/]+/[^/[:space:]]+$ ]] || [[ "$args" =~ repos/[^/]+/[^/[:space:]]+[[:space:]] ]]; then
  emit "{\"full_name\": \"example-org/document\", \"default_branch\": \"main\", \"private\": false}"
else
  emit "{}"
fi
