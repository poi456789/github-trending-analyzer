#!/usr/bin/env python3
import json, sys
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from html.parser import HTMLParser

class GHTrendingParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.projects = []
        self._in_article = False
        self._div_count = 0
        self._cur = {}
        self._current_tag = ""
        self._capture = False
        self._capture_text = ""
        
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get('class', '')
        
        if tag == 'article' and 'Box-row' in cls:
            self._in_article = True
            self._cur = {}
            self._div_count = 0
            
        if not self._in_article:
            return
            
        if tag == 'h2' and 'h3' in cls:
            self._current_tag = 'name'
            self._capture = True
            self._capture_text = ""
        elif tag == 'p' and cls and 'col-9' in cls:
            self._current_tag = 'desc'
            self._capture = True
            self._capture_text = ""
        elif tag == 'a' and a.get('href', '').startswith('/'):
            # Could be a language or topic link, skip if name/desc already captured
            pass
            
        if self._in_article and tag == 'div':
            self._div_count += 1
            
    def handle_endtag(self, tag):
        if not self._in_article:
            return
            
        if tag == 'article':
            if self._cur.get('name'):
                self.projects.append(self._cur)
            self._in_article = False
            self._cur = {}
            
        if self._capture:
            if tag in ('h2', 'p'):
                text = self._capture_text.strip()
                if self._current_tag == 'name':
                    self._cur['repo'] = text.replace('\n', '').replace(' ', '')
                elif self._current_tag == 'desc' and text:
                    self._cur['description'] = text
                self._capture = False
                self._current_tag = ""
                self._capture_text = ""
                
    def handle_data(self, data):
        if self._in_article and self._capture:
            self._capture_text += data

    def handle_entityref(self, name):
        if self._in_article and self._capture:
            self._capture_text += f'&{name};'

def fetch_trending(time_range="daily"):
    url = f"https://github.com/trending?since={time_range}"
    req = Request(url, headers={
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml",
    })
    try:
        with urlopen(req, timeout=15) as resp:
            raw = resp.read().decode('utf-8', errors='replace')
    except (URLError, HTTPError) as e:
        return json.dumps({"error": f"请求失败: {e}"})
    
    parser = GHTrendingParser()
    parser.feed(raw)
    
    if not parser.projects:
        # Fallback: try regex extraction
        import re
        pattern = r'<article[^>]*class="[^"]*Box-row[^"]*"[^>]*>.*?<h2[^>]*class="[^"]*h3[^"]*"[^>]*>.*?<a[^>]*href="/([^"]+)"[^>]*>.*?</a>.*?<p[^>]*class="[^"]*col-9[^"]*"[^>]*>(.*?)</p>'
        matches = re.findall(pattern, raw, re.DOTALL)
        for repo_path, desc_html in matches:
            desc = re.sub(r'<[^>]+>', '', desc_html).strip()
            parser.projects.append({
                "repo": repo_path.strip(),
                "description": desc if desc else "无描述",
                "url": f"https://github.com/{repo_path.strip()}"
            })
    
    for p in parser.projects:
        p.setdefault('description', '无描述')
        p.setdefault('repo', 'unknown/unknown')
        p['url'] = f"https://github.com/{p['repo']}"
    
    return json.dumps(parser.projects, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    r = sys.argv[1] if len(sys.argv) > 1 else "daily"
    print(fetch_trending(r))
