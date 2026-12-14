"""Render a weekly Markdown article with the inline styles of mdnice theme 5.

Usage: python3 render_green.py SOURCE.md OUTPUT_DIR --image-base PUBLIC_BASE_URL
Dependencies: markdown-it-py, beautifulsoup4, playwright (with Chromium).
"""
import argparse
import base64
from html import escape
import json
import mimetypes
from pathlib import Path
import shutil
import zipfile
from urllib.parse import quote, unquote, urljoin, urlsplit

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from playwright.sync_api import sync_playwright

GREEN = '#35b378'
THEME = json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'mdnice-green.json').read_text())['styles']


def render_body(markdown, source, destination, image_base, account_name, account_url):
    doc = BeautifulSoup(MarkdownIt('commonmark', {'html': False}).render(markdown), 'html.parser')
    for img in doc.find_all('img'):
        src = img['src']
        if not urlsplit(src).scheme and not src.startswith('/'):
            asset = source.parent / unquote(src)
            local = destination / 'assets' / asset.name
            local.parent.mkdir(exist_ok=True)
            shutil.copyfile(asset, local)
            img['src'] = urljoin(image_base.rstrip('/') + '/', quote(asset.name))
            img['data-local-src'] = 'assets/' + quote(asset.name)
        elif src.startswith('/'):
            img['src'] = urljoin(image_base, src)
        img['style'] = THEME['img'] + 'width:auto;height:auto;max-width:100%;'
    for element in doc.select('h2, h3'):
        span = doc.new_tag('span', style=THEME[element.name + ' .content'])
        for child in list(element.contents):
            span.append(child.extract())
        element.append(span)
    references = []
    for anchor in doc.find_all('a', href=True):
        title, href = anchor.get_text(strip=True), anchor['href']
        if (title, href) not in references:
            references.append((title, href))
        anchor['style'] = f'color:{GREEN};text-decoration:underline;'
        note = doc.new_tag('sup', style=f'font-size:11px;color:{GREEN};')
        note.string = str(references.index((title, href)) + 1)
        anchor.insert_after(note)
    if references:
        label = doc.new_tag('p')
        label.string = '参考链接'
        doc.append(label)
        for n, (title, href) in enumerate(references, 1):
            entry = doc.new_tag('p', style='font-size:12px;line-height:1.7;color:#777;overflow-wrap:anywhere;')
            entry.string = f'[{n}] {title}　{href}'
            doc.append(entry)
    if account_url:
        footer = doc.new_tag('p', attrs={'data-account-footer': 'true'})
        profile = doc.new_tag('a', href=account_url, style=f'color:{GREEN};text-decoration:underline;')
        profile.string = account_name
        footer.append(profile)
        doc.append(footer)
    for tag in ['p', 'h2', 'h3', 'blockquote', 'ul', 'strong', 'code']:
        for el in doc.find_all(tag):
            if not el.get('style'):
                el['style'] = THEME[tag]
    for el in doc.select('blockquote p'):
        el['style'] = THEME['blockquote p']
    for el in doc.find_all('li'):
        el['style'] = THEME['li > section']
    return '<section id="article" style="padding:0 10px;font-family:Optima,\'PingFang SC\',sans-serif;word-break:break-word;">' + str(doc) + '</section>'


def make_preview(rich, destination, title, author='', summary='', source_url=''):
    """Preview local files; keep public URLs only in the rich-text copy payload."""
    doc = BeautifulSoup(rich, 'html.parser')
    cards, downloads = [], []
    for index, img in enumerate(doc.find_all('img'), 1):
        public = img['src']
        local = img.get('data-local-src')
        img['data-publish-src'] = public
        if local:
            img['src'] = local
            downloads.append(destination / unquote(local))
            alt = img.get('alt', f'配图 {index}')
            # Keep file:// clipboard access independent of CORS. This data is only
            # in the helper card, never in the article pasted into the editor.
            asset = downloads[-1]
            mime = mimetypes.guess_type(asset.name)[0] or 'application/octet-stream'
            preview = 'data:' + mime + ';base64,' + base64.b64encode(asset.read_bytes()).decode('ascii')
            cards.append(f'''<div class="asset-card"><img src="{preview}" alt="{escape(alt, quote=True)}">
<p>{index}. {escape(alt)}</p><button data-copy-image="{escape(local, quote=True)}">复制图片 {index}</button>
<a href="{escape(local, quote=True)}" download>下载原图</a><span class="asset-status" aria-live="polite"></span></div>''')
    with zipfile.ZipFile(destination / '配图.zip', 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for asset in dict.fromkeys(downloads):
            archive.write(asset, asset.name)
    fields = []
    for key, label, value in [('title', '标题', title), ('author', '作者', author),
                              ('summary', '摘要', summary), ('url', '原文链接', source_url)]:
        if value:
            fields.append(f'<p><b>{label}</b>　<span id="release-{key}">{escape(value)}</span> '
                          f'<button data-copy="release-{key}">复制{label}</button></p>')
    covers = '　'.join(f'<a href="{name}.png" download>{label}</a>' for name, label in
                        [('cover-wide', '下载横版封面'), ('cover-square', '下载方版封面')]
                        if (destination / (name + '.png')).exists())
    controls = '''<aside class="release-meta">''' + ''.join(fields) + '<p>' + covers + '</p>' + '''
<p>原创、转载授权、赞赏和合集：按本次稿件的发布配置在后台核对。</p>
<p>文末通过公众号编辑器插入本次目标账号的名片。当前为本地预览，尚未存入公众号后台。</p>
</aside><nav><button id="copy">复制绿意正文</button><span id="status" aria-live="polite"></span></nav>
<div id="offline-copy"></div>
<details><summary>逐张复制图片或下载上传</summary>
<p>整篇复制会使用图片外链。若微信无法导入，可逐张粘贴或上传原图。保存草稿后请检查图片是否加载成功。</p>
<p><a href="配图.zip" download>下载全部配图</a></p><div class="asset-grid">''' + ''.join(cards) + '</div></details>'
    css = '''body{max-width:680px;margin:24px auto;padding:0 18px;color:#222;font-family:"PingFang SC",sans-serif}nav{margin:24px 0}button{background:#27784e;color:white;border:0;padding:10px 18px;font-size:15px;border-radius:5px;cursor:pointer}#status,.asset-status{margin-left:12px;font-size:13px}h1{font-size:24px}.release-meta{background:#f2f8f4;padding:16px;border-radius:8px}.release-meta p{line-height:1.7}details{margin:20px 0;padding:14px;border:1px solid #ccdcd1;border-radius:8px}.asset-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.asset-card img{width:100%;height:130px;object-fit:contain;background:#eee}.asset-card a{display:inline-block;margin:8px}.asset-card p{font-size:13px}.asset-status{display:block}'''
    script_source = Path(__file__).resolve().parents[1] / 'assets' / 'copy_article.js'
    shutil.copyfile(script_source, destination / 'copy_article.js')
    return ('<!doctype html><html lang="zh-CN"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><title>公众号预览</title>'
            '<style>' + css + '</style>' + controls + '<h1>' + escape(title) + '</h1>'
            + str(doc) + '<script src="copy_article.js"></script></html>')


def make_covers(directory, cover):
    # Keep the original screenshot in the article. These two viewport crops preview WeChat's layouts.
    mime = mimetypes.guess_type(cover.name)[0] or 'image/jpeg'
    image_url = 'data:' + mime + ';base64,' + base64.b64encode(cover.read_bytes()).decode('ascii')
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, width, height in [('cover-wide', 2115, 900), ('cover-square', 900, 900)]:
            page = browser.new_page(viewport={'width': width, 'height': height})
            page.set_content('<style>*{margin:0}img{width:100vw;height:100vh;object-fit:cover;display:block}</style><img>')
            page.locator('img').evaluate('(img, url) => {img.src = url; return img.decode()}', image_url)
            page.screenshot(path=str(directory / (name + '.png')))
            page.close()
        browser.close()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('markdown', type=Path)
    cli.add_argument('output', type=Path)
    cli.add_argument('--image-base', required=True)
    cli.add_argument('--title', help='Title used by the WeChat series, including its issue punctuation')
    cli.add_argument('--author', default='')
    cli.add_argument('--summary', default='')
    cli.add_argument('--source-url', default='')
    cli.add_argument('--cover', type=Path, help='Existing screenshot or photo for the two cover previews')
    cli.add_argument('--account-name')
    cli.add_argument('--account-url', help='Reader-facing profile URL for the offline preview')
    args = cli.parse_args()
    source = args.markdown.resolve()
    dst = args.output
    dst.mkdir(parents=True, exist_ok=True)
    text = source.read_text()
    if bool(args.account_name) != bool(args.account_url):
        cli.error('Supply both --account-name and --account-url for a profile link.')
    article = text
    if text.startswith('---\n'):
        _, boundary, article = text[4:].partition('\n---\n')
        if not boundary:
            cli.error('Unclosed Markdown front matter')
    first, _, remainder = article.strip().partition('\n')
    has_title = first.startswith('# ')
    source_title = first[2:].strip() if has_title else source.stem
    title = args.title or source_title
    body = remainder if has_title else article
    rich = render_body(body.strip(), source, dst, args.image_base, args.account_name, args.account_url)
    (dst / 'article.html').write_text('<!doctype html><meta charset="utf-8">' + rich)
    if args.cover:
        make_covers(dst, args.cover)
    (dst / 'preview.html').write_text(make_preview(rich, dst, title, args.author, args.summary, args.source_url))



if __name__ == '__main__':
    main()
