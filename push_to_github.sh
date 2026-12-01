#!/usr/bin/env bash
# Usage: ./push_to_github.sh https://github.com/<username>/hello-gemini.git
set -e
if [ -z "$1" ]; then echo "Usage: $0 <github-repo-url>"; exit 1; fi
git init
git add .
echo "--- Files to be committed (make sure .env is NOT listed) ---"
git status --short
git commit -m "Day 01: first Gemini API call"
git branch -M main
git remote add origin "$1"
git push -u origin main
