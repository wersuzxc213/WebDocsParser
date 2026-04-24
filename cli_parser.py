import os
import shutil
import requests
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


# OrProject Anthropic Claude API
API_KEY = 'sk-ant-f8sN82QD4jbmVoamFpJxSNprLwgeH9fIUsohbEDr'
MODEL = 'claude-haiku-4.5'
API_URL = 'https://orproject.online/v1/messages'
HEADERS = {
    'x-api-key': API_KEY,
    'content-type': 'application/json',
    'anthropic-version': '2023-06-01'
}

#401 fetch_urls
def fetch_urls(entry_url):
    # Remove fragment from entry URL
    base_url = entry_url.split('#')[0].rstrip('/')
    
    q = [base_url]
    seen = set([base_url])
    result = []
    
    while q:
        url = q.pop()
        try:
            r = requests.get(url, timeout=20)
            r.encoding = 'utf-8'
            soup = BeautifulSoup(r.text, 'html.parser')
            for a in soup.find_all('a', href=True):
                link = urljoin(url, a['href'])
                # Remove fragment from link
                clean_link = link.split('#')[0]
                # Only add if it's a different page, not just a fragment
                if (clean_link.startswith(base_url) and 
                    clean_link not in seen and 
                    clean_link != base_url and
                    clean_link != url.split('#')[0]):
                    seen.add(clean_link)
                    q.append(clean_link)
                    result.append(clean_link)
        except Exception as e:
            print(f'fetch_urls error: {e}')
    
    return result

#401 download_and_save
def download_and_save(url, folder):
    try:
        r = requests.get(url, timeout=20)
        r.encoding = 'utf-8'
        fname = urlparse(url).path.strip('/').replace('/', '_') or 'index'
        fpath = os.path.join(folder, fname + '.txt')
        with open(fpath, 'w', encoding='utf-8') as f:
            soup = BeautifulSoup(r.text, 'html.parser')
            f.write(soup.get_text('\n'))
        print(f'{url} 401 download_and_save success')
        return fpath
    except Exception as e:
        print(f'download_and_save error: {e}')
        return None

#401 process_file_ai
def process_file_ai(fpath, out_folder, fmt, lang):
    try:
        with open(fpath, encoding='utf-8') as f:
            text = f.read()
        sys_prompt = 'Очисти текст от мусора, синтаксиса, лишней воды, сохрани только суть, не упусти детали.'
        if fmt == 'md':
            sys_prompt = 'Очисти текст от мусора, синтаксиса, лишней воды, оформи как markdown, сохрани только суть, не упусти детали.'
        if lang != 'english':
            sys_prompt += f' Переведи на {lang}.'
        for _ in range(3):
            try:
                data = {
                    'model': MODEL,
                    'max_tokens': 2048,
                    'messages': [
                        {'role': 'user', 'content': sys_prompt + '\n' + text}
                    ]
                }
                resp = requests.post(
                    API_URL,
                    headers=HEADERS,
                    json=data,
                    timeout=60
                )
                if resp.status_code == 404:
                    raise Exception('404')
                if resp.status_code == 429:
                    time.sleep(10)
                    continue
                resp.raise_for_status()
                result_json = resp.json()
                # Extract text from OrProject API response format
                if 'content' in result_json and isinstance(result_json['content'], list):
                    result = result_json['content'][0].get('text', '')
                else:
                    result = ''
                
                if result:
                    fname = os.path.basename(fpath)
                    out_path = os.path.join(out_folder, fname.replace('.txt', f'.{fmt}'))
                    with open(out_path, 'w', encoding='utf-8') as f:
                        f.write(result)
                    print(f'{fpath} 401 process_file_ai success')
                    return out_path
            except Exception as e:
                print(f'process_file_ai error (attempt): {e}')
                time.sleep(2)
        return None
    except Exception as e:
        print(f'process_file_ai error: {e}')
        return None

#401 move_file
def move_file(src, dst_folder):
    try:
        os.makedirs(dst_folder, exist_ok=True)
        shutil.move(src, dst_folder)
        print(f'{src} 401 move_file success')
    except Exception as e:
        print(f'move_file error: {e}')

#401 merge_files
def merge_files(folder, out_path):
    try:
        files = [os.path.join(folder, f) for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
        with open(out_path, 'w', encoding='utf-8') as out:
            for f in files:
                out.write(f"<{os.path.basename(f)}>\n")
                with open(f, encoding='utf-8') as inp:
                    out.write(inp.read() + "\n")
        print(f'{out_path} 401 merge_files success')
    except Exception as e:
        print(f'merge_files error: {e}')

def main():
    # Interactive input with defaults
    url = input("Enter URL: ").strip()
    if not url:
        print("Error: URL is required")
        return
    
    work_path = input("Enter working folder (default: .\\work): ").strip()
    if not work_path:
        work_path = ".\\work"
    
    output_name = input("Enter output file name (default: readyfile): ").strip()
    if not output_name:
        output_name = "readyfile"
    
    fmt = input("Enter format (plain/md, default: md): ").strip()
    if not fmt or fmt not in ['plain', 'md']:
        fmt = 'md'
    
    lang = input("Enter language (default: english): ").strip()
    if not lang:
        lang = 'english'
    
    print("ready to work")
    
    work = os.path.abspath(work_path)
    raw = os.path.join(work, 'raw')
    ready = os.path.join(work, 'ready')
    success = os.path.join(work, 'successfull')
    os.makedirs(raw, exist_ok=True)
    os.makedirs(ready, exist_ok=True)
    os.makedirs(success, exist_ok=True)
    urls = fetch_urls(url)
    files = []
    for u in urls:
        f = download_and_save(u, raw)
        if f:
            files.append(f)
    processed = []
    for f in files:
        out = process_file_ai(f, ready, fmt, lang)
        if out:
            move_file(out, success)
            processed.append(os.path.join(success, os.path.basename(out)))
    merge_files(success, os.path.join(work, output_name + '.txt'))

if __name__ == '__main__':
    main()
