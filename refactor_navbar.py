#!/usr/bin/env python3
"""
4Achievers Website Navbar Refactoring Script
============================================
Strategy:
  - Navbar block = from <header role="navigation"> through the last line before
    the first <section|<style|<main after the mobile-menu-drawer
  - Replace this block in ALL HTML files with a JS fetch include
  - Save the extracted navbar to /components/navbar.html
"""

import os
import re
import glob

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
COMPONENTS_DIR = os.path.join(BASE_DIR, "components")

os.makedirs(COMPONENTS_DIR, exist_ok=True)

# ─────────────────────────────────────────────────────────────────────────────
# Helper: find navbar bounds in a file's lines list
# Returns (header_start, content_start) or (None, None)
# header_start  = index of line containing <header role="navigation"
# content_start = index of line that starts the real page content
# ─────────────────────────────────────────────────────────────────────────────

CONTENT_STARTERS = ('<section', '<style', '<main', '<!-- HERO', '<!-- hero',
                    '<div class="container', '<div id="main', '<div class="main')

def find_navbar_bounds(lines):
    h_start = None
    d_start = None

    for i, line in enumerate(lines):
        if h_start is None and '<header role="navigation"' in line:
            h_start = i
        if h_start is not None and d_start is None and 'id="mobile-menu-drawer"' in line:
            d_start = i

    if h_start is None:
        return None, None

    # Find content start after drawer (or after header if no drawer)
    search_from = d_start if d_start else h_start
    c_start = None
    for i in range(search_from + 1, len(lines)):
        stripped = lines[i].strip()
        if any(stripped.startswith(s) for s in CONTENT_STARTERS):
            c_start = i
            break

    # If we found content_start, the nav block is lines[h_start : c_start]
    return h_start, c_start

# ─────────────────────────────────────────────────────────────────────────────
# STEP 1: Extract navbar from index.html
# ─────────────────────────────────────────────────────────────────────────────

INDEX_FILE = os.path.join(BASE_DIR, "index.html")

with open(INDEX_FILE, "r", encoding="utf-8", errors="ignore") as f:
    index_lines = f.read().split('\n')

h_start, c_start = find_navbar_bounds(index_lines)

if h_start is None or c_start is None:
    print("ERROR: Could not extract navbar from index.html")
    exit(1)

navbar_lines = index_lines[h_start:c_start]
navbar_html = '\n'.join(navbar_lines)

navbar_file = os.path.join(COMPONENTS_DIR, "navbar.html")
with open(navbar_file, "w", encoding="utf-8") as f:
    f.write(navbar_html)

print(f"✅ Extracted navbar ({len(navbar_lines)} lines, {len(navbar_html)} chars) → components/navbar.html")

# ─────────────────────────────────────────────────────────────────────────────
# STEP 2: Define the JS fetch include snippet
# All pages are at the root level so the path is simply 'components/navbar.html'
# For pages in subdirectories, we dynamically resolve the relative path.
# ─────────────────────────────────────────────────────────────────────────────

NAVBAR_INCLUDE = """<div id="navbar-placeholder"></div>
<script>
(function() {
  // Dynamically load the shared navbar component
  var path = window.location.pathname;
  var parts = path.split('/').filter(Boolean);
  // All pages are at root, so navbar is always at /components/navbar.html
  var navbarUrl = '/components/navbar.html';
  
  fetch(navbarUrl)
    .then(function(res) {
      if (!res.ok) {
        // Fallback: try relative path
        return fetch('components/navbar.html').then(function(r) { return r; });
      }
      return res;
    })
    .then(function(res) { return res.text(); })
    .then(function(html) {
      var placeholder = document.getElementById('navbar-placeholder');
      if (placeholder) {
        placeholder.outerHTML = html;
        // Initialize header.js interactions
        if (typeof initHeaderJS === 'function') {
          initHeaderJS();
        } else {
          var s = document.createElement('script');
          s.src = '2026_js/header.js';
          document.body.appendChild(s);
        }
      }
    })
    .catch(function(e) { console.warn('[4Achievers] Navbar component load failed:', e); });
})();
</script>"""

# ─────────────────────────────────────────────────────────────────────────────
# STEP 3: Process ALL HTML files
# ─────────────────────────────────────────────────────────────────────────────

html_files = sorted(glob.glob(os.path.join(BASE_DIR, "*.html")))
# Exclude components/templates subdirectories
html_files = [f for f in html_files if not f.startswith(COMPONENTS_DIR)]

print(f"\nProcessing {len(html_files)} HTML files...\n")

processed = 0
skipped = 0
errors = []

for filepath in html_files:
    filename = os.path.basename(filepath)
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        lines = content.split('\n')
        h_start, c_start = find_navbar_bounds(lines)

        if h_start is None:
            skipped += 1
            # Uncomment below for verbose skip logging:
            # print(f"  ⚠️  {filename}: no navbar found, skipping")
            continue

        if c_start is None:
            # Can't find content start - skip to avoid corruption
            skipped += 1
            print(f"  ⚠️  {filename}: cannot find content start, skipping")
            continue

        # Replace navbar block with include snippet
        new_lines = lines[:h_start] + [NAVBAR_INCLUDE] + lines[c_start:]
        new_content = '\n'.join(new_lines)

        # Remove any standalone header.js <script> tags (it's now loaded dynamically)
        new_content = re.sub(
            r'\s*<script[^>]+2026_js/header\.js[^>]*>\s*</script>',
            '',
            new_content
        )

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(new_content)

        processed += 1
        if processed % 100 == 0:
            print(f"  ... processed {processed} files so far")

    except Exception as e:
        errors.append((filename, str(e)))
        print(f"  ❌ {filename}: {e}")

print(f"\n{'='*60}")
print(f"REFACTORING COMPLETE!")
print(f"  ✅ Processed : {processed}")
print(f"  ⏭️  Skipped   : {skipped}")
print(f"  ❌ Errors    : {len(errors)}")

if errors:
    print("\nFiles with errors:")
    for fname, err in errors:
        print(f"  {fname}: {err}")

print(f"\n📁 Navbar saved to: components/navbar.html")
print(f"🔧 All pages now use: <div id='navbar-placeholder'></div> + JS fetch")
