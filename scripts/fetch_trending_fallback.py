"""
github-trending-analyzer — 数据抓取脚本 (standard library fallback)

原始版本使用 requests + BeautifulSoup4，当环境缺少依赖时自动降级至此版本。
零外部依赖，纯 Python 标准库 (urllib + html.parser + re)。

用法：
    python3 scripts/fetch_trending.py [daily|weekly|monthly]
"""

import urllib.request
import urllib.error
import html.parser
import json
import sys
import re


class TrendingParser(html.parser.HTMLParser):
    """Parse GitHub Trending page to extract project info (zero deps)."""

    def __init__(self):
        super().__init__()
        self.projects = []
        self.in_article = False
        self.in_h2 = False
        self.in_link = False
        self.in_desc = False
        self.current = {}
        self.collect_text = ""
        self._tag_stack = []

    def _is_article_start(self, tag, attrs):
        classes = dict(attrs).get("class", "")
        return tag == "article" and "Box-row" in classes

    def _is_h2_link(self, tag, attrs):
        if tag != "a":
            return False
        href = dict(attrs).get("href", "")
        return bool(re.match(r"^/[^/]+/[^/]+$", href))

    def handle_starttag(self, tag, attrs):
        ad = dict(attrs)
        cls = ad.get("class", "")

        if self._is_article_start(tag, attrs):
            self.in_article = True
            self.current = {}
            self._tag_stack = [tag]
            return

        if not self.in_article:
            return

        self._tag_stack.append(tag)

        if tag == "h2" and "h3" in cls:
            self.in_h2 = True
            return

        if self.in_h2 and self._is_h2_link(tag, attrs):
            self.in_link = True
            self.collect_text = ""
            return

        if tag == "p" and "col-9" in cls:
            self.in_desc = True
            self.collect_text = ""
            return

    def handle_data(self, data):
        if self.in_link or self.in_desc:
            self.collect_text += data

    def handle_endtag(self, tag):
        if not self.in_article:
            return

        if tag == "article":
            self.in_article = False
            if "repo" in self.current:
                self.projects.append(self.current)
            self.current = {}
            return

        if self.in_link and tag == "a":
            self.in_link = False
            text = re.sub(r'\s+', '', self.collect_text.strip())
            if text:
                self.current["repo"] = text
                self.current["url"] = f"https://github.com/{text}"
            return

        if self.in_desc and tag == "p":
            self.in_desc = False
            text = self.collect_text.strip()
            self.current["description"] = text if text else "无描述"
            return

        if self._tag_stack and self._tag_stack[-1] == tag:
            self._tag_stack.pop()
        if self.in_h2 and tag == "h2":
            self.in_h2 = False


def fetch_github_trending(time_range="daily"):
    url = f"https://github.com/trending?since={time_range}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:109.0) "
                "Gecko/20100101 Firefox/117.0"
            )
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            html_content = resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, urllib.error.HTTPError,
            OSError, TimeoutError) as e:
        return json.dumps(
            {"error": f"网络请求失败: {str(e)}", "action": "auto_debug_required"},
            ensure_ascii=False, indent=2,
        )

    parser = TrendingParser()
    parser.feed(html_content)

    # Fallback: regex extraction if parser found nothing
    if not parser.projects:
        html_clean = re.sub(r'<!--.*?-->', '', html_content, flags=re.DOTALL)
        pattern = re.compile(
            r'<h2[^>]*class="[^"]*h3[^"]*"[^>]*>.*?'
            r'<a[^>]*href="/([^"/]+/[^"/]+)"[^>]*>'
            r'\s*<span[^>]*>(.*?)</span>',
            re.DOTALL,
        )
        desc_pattern = re.compile(
            r'<p[^>]*class="col-9[^"]*"[^>]*>(.*?)</p>', re.DOTALL
        )
        descriptions = desc_pattern.findall(html_clean)
        for i, (repo, _) in enumerate(pattern.findall(html_clean)):
            desc = (
                re.sub(r'<[^>]+>', '', descriptions[i]).strip()
                if i < len(descriptions)
                else "无描述"
            )
            repo_clean = re.sub(r'\s+', '', repo)
            parser.projects.append({
                "repo": repo_clean,
                "description": desc,
                "url": f"https://github.com/{repo_clean}",
            })

    return json.dumps(parser.projects, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    range_param = sys.argv[1] if len(sys.argv) > 1 else "daily"
    print(fetch_github_trending(range_param))
