from cli_parser import fetch_urls, download_and_save, process_file_ai
import os

print("Testing workflow with gngn.my documentation")
print("=" * 70)

# Test 1: Fetch URLs
print("\n1. Fetching URLs from https://gngn.my/docs/en/")
urls = fetch_urls('https://gngn.my/docs/en/')
print(f"   Found {len(urls)} URLs (should be actual pages, not fragments)")
for url in urls[:3]:
    print(f"   - {url}")

# Test 2: Download first 2 pages
print("\n2. Downloading first 2 pages...")
work = os.path.abspath('.\\work')
raw = os.path.join(work, 'raw')
ready = os.path.join(work, 'ready')
os.makedirs(raw, exist_ok=True)
os.makedirs(ready, exist_ok=True)

downloaded = []
for url in urls[:2]:
    f = download_and_save(url, raw)
    if f:
        downloaded.append(f)
        file_size = os.path.getsize(f)
        print(f"   ✓ Downloaded: {os.path.basename(f)} ({file_size} bytes)")

# Test 3: Process with OrProject AI
print("\n3. Processing pages with OrProject AI (claude-haiku-4.5)...")
for fpath in downloaded:
    print(f"\n   Processing: {os.path.basename(fpath)}")
    out = process_file_ai(fpath, ready, 'md', 'english')
    if out:
        out_size = os.path.getsize(out)
        print(f"   ✓ SUCCESS: {os.path.basename(out)} ({out_size} bytes)")
    else:
        print(f"   ✗ FAILED: Could not process with AI")

print("\n" + "=" * 70)
print("Test completed!")
