#!/usr/bin/env python3
"""
4Achievers — UI Cleanup Script
================================
Removes the following from ALL HTML pages:
  1. LPA / Placement ticker strip (<aside aria-label="Recent Student Placements Ticker">)
     + its immediately following inline <style> block (marquee CSS)
  2. Bottom sticky Quick Action Bar (<nav aria-label="Quick Action Bar">)
  3. Any remaining orphaned marquee CSS inline style blocks
  4. In the 2nd larger style block: strips only .marquee-wrapper/.marquee-content
     CSS rules, leaving all other rules intact

NOTE: The "More" dropdown in components/navbar.html already contains all
required action items (Book Free Demo, Salary Trends, etc.) from previous work.

Usage:
  python3 cleanup_ui.py           ← applies to all HTML pages
  python3 cleanup_ui.py --dry-run ← preview changes without writing
"""

import os
import re
import glob
import sys

DRY_RUN = '--dry-run' in sys.argv
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ─────────────────────────────────────────────────────────────────────────────
# Patterns to remove
# ─────────────────────────────────────────────────────────────────────────────

# 1. LPA Ticker: the <aside> element + optional immediate marquee <style> block
TICKER_PATTERN = re.compile(
    r'<aside\s+role="complementary"\s+aria-label="Recent Student Placements Ticker".*?</aside>'
    r'(?:\s*<style>\s*/\*[^*]*Add this to your CSS[^<]*</style>)?',
    re.DOTALL
)

# 2. Bottom sticky Quick Action Bar nav
STICKY_NAV_PATTERN = re.compile(
    r'<nav\s+aria-label="Quick Action Bar".*?</nav>',
    re.DOTALL
)

# 3. Orphaned marquee-only CSS style blocks (standalone, no other content)
#    These are <style>...</style> blocks that ONLY contain marquee-related rules
ORPHAN_MARQUEE_CSS_PATTERN = re.compile(
    r'<style>\s*'
    r'(?:/\*[^*]*(?:Add this to your CSS|marquee)[^<]*)?'
    r'\s*@keyframes\s+marquee\s*\{[^}]*\}\s*'
    r'\.animate-marquee\s*\{[^}]*\}\s*'
    r'(?:\.marquee-wrapper:hover\s+\.animate-marquee\s*\{[^}]*\}\s*)?'
    r'</style>',
    re.DOTALL
)

# 4. In larger style blocks: remove only marquee-related CSS rules
#    (These blocks have other useful CSS we must preserve)
def strip_marquee_from_style(style_content):
    """Remove only marquee-related CSS rules from a style block's content."""
    rules_to_remove = [
        # /* Marquee Animation */ comment + rules
        r'/\*\s*Marquee Animation\s*\*/\s*'
        r'\.marquee-wrapper\s*\{[^}]*\}\s*'
        r'\.marquee-content\s*\{[^}]*\}\s*'
        r'@keyframes\s+scroll\s*\{[^}]*(?:\{[^}]*\}[^}]*)*\}',
        # Standalone marquee rules without comment
        r'\.marquee-wrapper\s*\{[^}]*\}',
        r'\.marquee-content\s*\{[^}]*\}',
        r'@keyframes\s+scroll\s*\{[^}]*(?:\{[^}]*\}[^}]*)*\}',
        r'\.marquee-wrapper:hover[^{]*\{[^}]*\}',
        r'@keyframes\s+marquee\s*\{[^}]*\}',
        r'\.animate-marquee\s*\{[^}]*\}',
    ]
    result = style_content
    for rule_pattern in rules_to_remove:
        result = re.sub(rule_pattern, '', result, flags=re.DOTALL)
    return result

def process_style_blocks_in_content(html):
    """Strip marquee CSS from all inline <style> blocks without removing the blocks."""
    def replace_style(m):
        original_content = m.group(1)
        # Only touch blocks that actually have marquee CSS
        if 'marquee' in original_content.lower() or 'animate-marquee' in original_content:
            cleaned = strip_marquee_from_style(original_content)
            # If the block is now empty (only whitespace), remove the whole block
            if cleaned.strip() == '':
                return ''
            return f'<style>{cleaned}</style>'
        return m.group(0)  # No change

    return re.sub(r'<style>(.*?)</style>', replace_style, html, flags=re.DOTALL)

# ─────────────────────────────────────────────────────────────────────────────
# Find all HTML files
# ─────────────────────────────────────────────────────────────────────────────

html_files = sorted(glob.glob(os.path.join(BASE_DIR, '*.html')))
html_files += sorted(glob.glob(os.path.join(BASE_DIR, 'templates', '*.html')))

# Exclude navbar component itself
components_dir = os.path.join(BASE_DIR, 'components')
html_files = [f for f in html_files if not f.startswith(components_dir)]

print(f"Processing {len(html_files)} HTML files...")
if DRY_RUN:
    print("  [DRY RUN — no files will be written]\n")

ticker_removed       = 0
sticky_removed       = 0
orphan_css_removed   = 0
style_cleaned        = 0
unchanged            = 0
errors               = []

for filepath in html_files:
    filename = os.path.basename(filepath)
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            html = f.read()

        original = html
        page_changed = False

        # ── 1. Remove LPA Ticker aside ─────────────────────────────────────
        if '<aside' in html and 'Placements Ticker' in html:
            new_html, n = TICKER_PATTERN.subn('', html)
            if n > 0:
                html = new_html
                ticker_removed += 1
                page_changed = True

        # ── 2. Remove bottom sticky Quick Action Bar ────────────────────────
        if 'Quick Action Bar' in html:
            new_html, n = STICKY_NAV_PATTERN.subn('', html)
            if n > 0:
                html = new_html
                sticky_removed += 1
                page_changed = True

        # ── 3. Remove orphan marquee-only style blocks ──────────────────────
        if 'animate-marquee' in html:
            new_html, n = ORPHAN_MARQUEE_CSS_PATTERN.subn('', html)
            if n > 0:
                html = new_html
                orphan_css_removed += 1
                page_changed = True

        # ── 4. Strip marquee CSS from larger style blocks ───────────────────
        if 'marquee' in html.lower():
            new_html = process_style_blocks_in_content(html)
            if new_html != html:
                html = new_html
                style_cleaned += 1
                page_changed = True

        # ── Write if changed ────────────────────────────────────────────────
        if page_changed:
            if not DRY_RUN:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(html)
            if ticker_removed % 100 == 1 or filename == 'index.html':
                print(f"  ✅ {filename}: cleaned")
        else:
            unchanged += 1

    except Exception as e:
        errors.append((filename, str(e)))
        print(f"  ❌ {filename}: {e}")

print(f"\n{'='*60}")
print(f"CLEANUP COMPLETE!")
print(f"  🗑️  LPA Ticker removed from    : {ticker_removed} pages")
print(f"  🗑️  Sticky nav removed from    : {sticky_removed} pages")
print(f"  🧹 Orphan marquee CSS removed  : {orphan_css_removed} pages")
print(f"  🧹 Marquee CSS stripped        : {style_cleaned} pages")
print(f"  ✅ Already clean               : {unchanged} pages")
print(f"  ❌ Errors                      : {len(errors)}")

if errors:
    print("\nErrors:")
    for f, e in errors:
        print(f"  {f}: {e}")

if DRY_RUN:
    print("\n[DRY RUN COMPLETE — no files were modified]")
