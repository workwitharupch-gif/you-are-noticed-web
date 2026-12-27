#!/usr/bin/env bash
set -euo pipefail

# One-command full-bundle deploy (Master Plan + 12-Page PDF + 13 Vector SVGs + 4 High-Res Art Plates + Live UI Showcase)
# to Cloudflare Pages: https://you-are-noticed-plan.pages.dev

ROOT="$(cd "$(dirname "$0")" && pwd)"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

echo "Staging complete You Are Noticed Team Hub + Design Language v3.2..."
cp "$ROOT/You_Are_Noticed_Team_Master_Plan_2027.html" "$STAGE/index.html"
cp "$ROOT/DESIGN.md" "$STAGE/DESIGN.md"
rsync -a \
  --exclude='._*' \
  --exclude='.DS_Store' \
  --exclude='archive/' \
  --exclude='You_Are_Noticed_Design_Language_v3_source.html' \
  "$ROOT/design-system" "$STAGE/"
rsync -a \
  --exclude='._*' \
  --exclude='.DS_Store' \
  --exclude='READY_TO_SWAP_3D_PROMPTS.md' \
  "$ROOT/site" "$STAGE/"

echo "Deploying full bundle ($(du -sh "$STAGE" | awk '{print $1}')) to Cloudflare Pages (you-are-noticed-plan)..."
npx -y wrangler@latest pages deploy "$STAGE" \
  --project-name=you-are-noticed-plan \
  --branch=main

echo "Live at: https://you-are-noticed-plan.pages.dev"
