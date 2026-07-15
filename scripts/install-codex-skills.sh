#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DESTINATION="${CODEX_HOME:-$HOME/.codex}/skills"
MODE="install"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dest)
      DESTINATION="$2"
      shift 2
      ;;
    --check)
      MODE="check"
      shift
      ;;
    *)
      echo "Unknown option: $1" >&2
      echo "Usage: $0 [--dest PATH] [--check]" >&2
      exit 2
      ;;
  esac
done

ITEMS=(
  "_shared"
  "cfdna-discovery"
  "cfdna-replay"
  "cfdna-cancer-screening"
  "cfdna-cancer-profiling"
  "cfdna-cancer-monitoring"
  "cfdna-transplant"
  "cfdna-prenatal"
  "cfdna-tissue-origin"
)
LEGACY_ITEMS=("cfdna-research" "cfdna-reproduce" "cfdna-inspect")

if [[ "$MODE" == "check" ]]; then
  for item in "${ITEMS[@]}"; do
    if [[ ! -d "$DESTINATION/$item" ]]; then
      echo "Missing installed item: $DESTINATION/$item" >&2
      exit 1
    fi
    diff -qr "$ROOT/skills/$item" "$DESTINATION/$item" >/dev/null || {
      echo "Installed item differs: $item" >&2
      exit 1
    }
  done
  echo "cfDNA Skills installation is current in $DESTINATION"
  exit 0
fi

mkdir -p "$DESTINATION"
for item in "${LEGACY_ITEMS[@]}"; do
  rm -rf "$DESTINATION/$item"
done
for item in "${ITEMS[@]}"; do
  rm -rf "$DESTINATION/$item"
  cp -R "$ROOT/skills/$item" "$DESTINATION/$item"
done

echo "Installed cfDNA Skills in $DESTINATION"
echo "Available skills: cfdna-discovery, cfdna-replay, cfdna-cancer-screening, cfdna-cancer-profiling, cfdna-cancer-monitoring, cfdna-transplant, cfdna-prenatal, cfdna-tissue-origin"
