#!/usr/bin/env python3
"""
4Achievers Website — Remove Sticky Bottom Bars
================================================
Removes fixed bottom-0 nav/bar elements from all HTML pages.
Uses regex for reliable multi-line block removal.
"""

import os
import re
import glob

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

STICKY_MARKERS = [
    r'aria-label=["\']Quick Action Bar["\']',
    r'class=["\'][^"\']*fixed bottom-0[^"\']*["\']',
]

def remove_sticky_blocks(content):
    """
    Remove all sticky bottom nav/div blocks using regex.
    Handles cases where </nav><footer is on the same line.
    """
    original_len = len(content)
    
    # Strategy: find lines containing the sticky start marker,
    # then use regex to remove from that tag to its closing </nav>
    
    # Pattern 1: <nav ... aria-label="Quick Action Bar" ...> ... </nav>
    # The closing </nav> may be immediately followed by <footer on same line
    
    # We'll do two passes with different patterns
    
    # Pass 1: Remove standalone <nav>...</nav> blocks (Quick Action Bar pattern)
    # Match <nav ...Quick Action Bar...> through </nav>, preserving anything after </nav>
    content = re.sub(
        r'<nav\b[^>]*aria-label=["\']Quick Action Bar["\'][^>]*>.*?</nav>',
        '',
        content,
        flags=re.DOTALL
    )
    
    # Pass 2: Remove any remaining fixed bottom-0 nav blocks
    # This covers nav elements with class="fixed bottom-0 ..."
    content = re.sub(
        r'<nav\b[^>]*class="[^"]*fixed bottom-0[^"]*"[^>]*>.*?</nav>',
        '',
        content,
        flags=re.DOTALL
    )
    
    # Pass 3: Remove fixed bottom-0 div blocks (for index-style pages)
    # But exclude the scroll-to-top button (it has id="scrollToTopBtn")
    # Be careful not to remove too much — only top-level fixed-bottom bars
    # These have class="fixed bottom-0 left-0 w-full ..."
    content = re.sub(
        r'<(?:nav|div)\b[^>]*class="[^"]*fixed bottom-0 left-0 w-full[^"]*"[^>]*>.*?</(?:nav|div)>',
        '',
        content,
        flags=re.DOTALL
    )
    
    return content

# ─────────────────────────────────────────────────────────────────────────────
# Dry run: test on 3 files first
# ─────────────────────────────────────────────────────────────────────────────

def test_files():
    test = ['data-science-training.html', 'python-training.html', 'index.html']
    for fname in test:
        fpath = os.path.join(BASE_DIR, fname)
        if not os.path.exists(fpath):
            continue
        with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        before_count = content.count('Quick Action Bar') + content.count('fixed bottom-0 left-0 w-full')
        result = remove_sticky_blocks(content)
        after_count = result.count('Quick Action Bar') + result.count('fixed bottom-0 left-0 w-full')
        
        size_before = len(content)
        size_after = len(result)
        
        print(f'{fname}:')
        print(f'  Sticky occurrences: {before_count} → {after_count}')
        print(f'  Size: {size_before:,} → {size_after:,} bytes (removed {size_before-size_after:,})')
        
        # Check footer is still there
        has_footer = '<footer' in result
        print(f'  Footer preserved: {has_footer}')
        print()

print("=== DRY RUN TEST ===")
test_files()

# ─────────────────────────────────────────────────────────────────────────────
# Main: process all HTML files
# ─────────────────────────────────────────────────────────────────────────────

print("=== PROCESSING ALL FILES ===\n")

html_files = sorted(glob.glob(os.path.join(BASE_DIR, '*.html')))
components_dir = os.path.join(BASE_DIR, 'components')
html_files = [f for f in html_files if not f.startswith(components_dir)]

processed = 0
skipped = 0
errors = []

for filepath in html_files:
    filename = os.path.basename(filepath)
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        original = content
        result = remove_sticky_blocks(content)
        
        if result != original:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(result)
            processed += 1
            if processed <= 5 or processed % 200 == 0:
                removed = len(original) - len(result)
                print(f"  ✅ {filename} (-{removed:,} bytes)")
        else:
            skipped += 1
    
    except Exception as e:
        errors.append((filename, str(e)))
        print(f"  ❌ {filename}: {e}")

print(f"\n{'='*60}")
print(f"DONE!")
print(f"  ✅ Modified : {processed}")
print(f"  ⏭️  Unchanged: {skipped}")
print(f"  ❌ Errors   : {len(errors)}")
if errors:
    for f, e in errors:
        print(f"  {f}: {e}")
