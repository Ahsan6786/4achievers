#!/usr/bin/env python3
"""
4Achievers Website — Full Build: Sync Navbar + Global CSS
==========================================================
1. Reads components/navbar.html (canonical source)
2. Replaces the navbar block in every HTML page using marker-based detection
3. Ensures global.css is linked in every page's <head>

Markers used to track the navbar block in pages:
  <!-- 4A_NAVBAR_START -->
  ... navbar HTML ...
  <!-- 4A_NAVBAR_END -->

Usage:
  python3 build_navbar.py          ← syncs navbar + CSS to all pages

After editing components/navbar.html, run this script again to propagate.
"""

import os
import re
import glob

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
COMPONENTS_DIR = os.path.join(BASE_DIR, "components")
NAVBAR_FILE = os.path.join(COMPONENTS_DIR, "navbar.html")
GLOBAL_CSS_HREF = "assets/css/global.css"

MARKER_START = "<!-- 4A_NAVBAR_START -->"
MARKER_END   = "<!-- 4A_NAVBAR_END -->"

# ─────────────────────────────────────────────────────────────────────────────
# Step 1: Read the canonical navbar component
# ─────────────────────────────────────────────────────────────────────────────

if not os.path.exists(NAVBAR_FILE):
    print(f"ERROR: components/navbar.html not found at {NAVBAR_FILE}")
    exit(1)

with open(NAVBAR_FILE, "r", encoding="utf-8", errors="ignore") as f:
    NAVBAR_HTML = f.read().strip()

WRAPPED_NAVBAR = f"{MARKER_START}\n{NAVBAR_HTML}\n{MARKER_END}"

print(f"✅ Loaded navbar component ({len(NAVBAR_HTML):,} chars, "
      f"{NAVBAR_HTML.count(chr(10)):,} lines)")

# ─────────────────────────────────────────────────────────────────────────────
# Step 2: Process all HTML files
# ─────────────────────────────────────────────────────────────────────────────

html_files = sorted(glob.glob(os.path.join(BASE_DIR, "*.html")))
# Also include templates and other subdirs
html_files += sorted(glob.glob(os.path.join(BASE_DIR, "templates", "*.html")))
# Exclude component files themselves
html_files = [f for f in html_files 
              if not f.startswith(COMPONENTS_DIR) 
              and os.path.basename(f) not in ("navbar.html",)]

print(f"\nProcessing {len(html_files)} HTML files...\n")

navbar_synced    = 0
navbar_injected  = 0
already_current  = 0
css_added        = 0
skipped          = 0
errors           = []

# CSS link to inject
CSS_LINK = f'<link rel="stylesheet" href="{GLOBAL_CSS_HREF}">'

for filepath in html_files:
    filename = os.path.basename(filepath)
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        original = content
        changed = False

        # ── A) Sync navbar ──────────────────────────────────────────────────
        if MARKER_START in content and MARKER_END in content:
            # Already has markers — replace everything between them
            pattern = re.compile(
                re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END),
                re.DOTALL
            )
            new_content = pattern.sub(WRAPPED_NAVBAR, content)
            if new_content != content:
                content = new_content
                navbar_synced += 1
                changed = True
            else:
                already_current += 1

        elif '<header role="navigation"' in content:
            # Has inlined navbar WITHOUT markers — wrap it with markers
            # Find the full navbar block: header + mobile drawer + lead modal

            header_start = content.find('<header role="navigation"')

            # Find mobile-menu-drawer end
            md_start = content.find('<div id="mobile-menu-drawer"')
            
            if md_start != -1:
                # Walk to find the closing </div> of mobile-menu-drawer
                inner = content[md_start:]
                depth = 0
                i = 0
                while i < len(inner):
                    if inner[i:i+4] == '<div':
                        depth += 1
                        i += 4
                    elif inner[i:i+6] == '</div>':
                        depth -= 1
                        if depth == 0:
                            md_end = md_start + i + 6
                            break
                        i += 6
                    else:
                        i += 1
                else:
                    md_end = content.find('</header>') + len('</header>')
            else:
                md_end = content.find('</header>') + len('</header>')

            # Find lead-modal end (if it immediately follows the drawer)
            # Lead modal is sometimes after the drawer, sometimes later in the page
            # We only wrap the header + mobile drawer block (that's the navbar)
            # Lead modal is part of page content, not the navbar component
            
            # Check if lead-modal immediately follows mobile drawer
            after_drawer = content[md_end:md_end+500].strip()
            if after_drawer.startswith('<div id="lead-modal"'):
                lm_start = content.find('<div id="lead-modal"', md_end)
                inner2 = content[lm_start:]
                depth = 0
                i = 0
                while i < len(inner2):
                    if inner2[i:i+4] == '<div':
                        depth += 1
                        i += 4
                    elif inner2[i:i+6] == '</div>':
                        depth -= 1
                        if depth == 0:
                            lm_end = lm_start + i + 6
                            break
                        i += 6
                    else:
                        i += 1
                else:
                    lm_end = md_end
                
                # Check for scripts immediately after lead modal that belong to navbar
                # (the openLeadForm/closeLeadForm/form submit scripts)
                # We'll wrap just header + mobile drawer + lead modal
                block_end = lm_end
            else:
                block_end = md_end

            old_navbar_block = content[header_start:block_end]
            content = (
                content[:header_start] +
                WRAPPED_NAVBAR + "\n" +
                content[block_end:]
            )
            navbar_injected += 1
            changed = True

        elif 'id="navbar-placeholder"' in content:
            # Old placeholder style — replace with wrapped navbar
            pattern = re.compile(
                r'<div id="navbar-placeholder"></div>\s*<script>.*?</script>',
                re.DOTALL
            )
            new_content = pattern.sub(WRAPPED_NAVBAR, content)
            if new_content != content:
                content = new_content
                navbar_injected += 1
                changed = True
            else:
                skipped += 1
        else:
            skipped += 1

        # ── B) Ensure global.css is linked ──────────────────────────────────
        if CSS_LINK not in content and '</head>' in content:
            # Add before </head>
            content = content.replace('</head>', f'    {CSS_LINK}\n</head>', 1)
            css_added += 1
            changed = True

        # ── C) Write if changed ─────────────────────────────────────────────
        if changed:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)

    except Exception as e:
        errors.append((filename, str(e)))
        print(f"  ❌ {filename}: {e}")

print(f"\n{'='*60}")
print(f"BUILD COMPLETE!")
print(f"  ✅ Navbar synced (markers existed)  : {navbar_synced}")
print(f"  💉 Navbar injected (new markers)    : {navbar_injected}")
print(f"  📌 Already current                  : {already_current}")
print(f"  🎨 Global CSS link added            : {css_added}")
print(f"  ⏭️  Skipped (no navbar found)        : {skipped}")
print(f"  ❌ Errors                           : {len(errors)}")
if errors:
    print("\nErrors:")
    for f, e in errors:
        print(f"  {f}: {e}")

print(f"\n💡 Edit components/navbar.html → run this script to propagate to all pages")
print(f"💡 Edit assets/css/global.css → changes apply automatically (no rebuild needed)")
