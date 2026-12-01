"""Paste a rendered article through the official editor's rich-text paste handler."""
import argparse
import json
from pathlib import Path
import subprocess

from bs4 import BeautifulSoup


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('session', help='OpenCLI session bound to the article editor tab')
    parser.add_argument('article', type=Path)
    parser.add_argument('--title', required=True)
    args = parser.parse_args()
    doc = BeautifulSoup(args.article.read_text(), 'html.parser')
    body = doc.select_one('#article')
    if not body:
        parser.error('article.html must contain the rendered #article section')
    for placeholder in body.select('[data-account-footer]'):
        placeholder.decompose()
    data = json.dumps({'title': args.title, 'html': str(body), 'text': body.get_text()}, ensure_ascii=False)
    script = """(async (article) => {
        const editor = document.querySelector('.rich_media_content .ProseMirror');
        const title = document.querySelector('.title-editor__input .ProseMirror');
        const normalize = text => text.replace(/\\s+/g, ' ').trim();
        if (location.hostname !== 'mp.weixin.qq.com' || !editor ||
            normalize(title?.textContent || '') !== normalize(article.title))
            throw Error('Open the intended article editor and fill its title first.');
        const copy = editor.cloneNode(true);
        copy.querySelectorAll('.editor_content_placeholder').forEach(el => el.remove());
        if (copy.textContent.trim() || copy.querySelector('img,mp-common-profile'))
            throw Error('The draft already has content. Inspect the existing draft before editing.');
        editor.focus();
        const transfer = new DataTransfer();
        transfer.setData('text/html', article.html);
        transfer.setData('text/plain', article.text);
        editor.dispatchEvent(new ClipboardEvent('paste', {
            bubbles: true, cancelable: true, clipboardData: transfer
        }));
        for (let attempt = 0; attempt < 50; attempt++) {
            if (editor.textContent.includes(article.text.trim().slice(-24)))
                return {inserted: true, images: editor.querySelectorAll('img[src]').length};
            await new Promise(resolve => setTimeout(resolve, 200));
        }
        throw Error('Paste has not been verified. Inspect the editor before retrying.');
    })(""" + data + ')'
    subprocess.run(['opencli', 'browser', args.session, 'eval', script], check=True)


if __name__ == '__main__':
    main()
