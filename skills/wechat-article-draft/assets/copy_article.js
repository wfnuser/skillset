// Preview images load from local files; rich-text copy uses the publication URLs.
document.querySelectorAll('[data-copy]').forEach(button => {
  button.onclick = async () => {
    const field = document.getElementById(button.dataset.copy);
    try {
      await navigator.clipboard.writeText(field.textContent);
      button.textContent = '已复制';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(field);
      const selection = getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = document.execCommand('copy') ? '已复制' : '请按 ⌘C 或 Ctrl+C';
    }
  };
});

async function copyRichText(content, success) {
  const copy = content.cloneNode(true);
  const status = document.getElementById('status');
  let external = 0;
  copy.querySelectorAll('img').forEach(img => {
    img.src = img.dataset.publishSrc || img.src;
    const host = new URL(img.src).hostname;
    if (host !== 'mmbiz.qpic.cn' && host !== 'mmbiz.qlogo.cn') external++;
    img.removeAttribute('data-local-src');
    img.removeAttribute('data-publish-src');
  });
  const html = copy.outerHTML;
  const text = content.isConnected ? content.innerText : content.textContent;
  const result = external
    ? `已复制正文，${external} 张外链图片仍需微信导入。失败时请分段复制。`
    : success;
  try {
    await navigator.clipboard.write([new ClipboardItem({
      'text/html': new Blob([html], {type: 'text/html'}),
      'text/plain': new Blob([text], {type: 'text/plain'})
    })]);
    status.textContent = result;
  } catch {
    // Preserve public URLs in the fallback instead of copying localhost assets.
    const onCopy = event => {
      event.clipboardData.setData('text/html', html);
      event.clipboardData.setData('text/plain', text);
      event.preventDefault();
    };
    document.addEventListener('copy', onCopy);
    let ok = false;
    try { ok = document.execCommand('copy'); }
    finally { document.removeEventListener('copy', onCopy); }
    status.textContent = ok ? result : '未能复制，请在浏览器中打开本预览后重试。';
  }
}

const article = document.getElementById('article');
document.getElementById('copy').onclick = () => copyRichText(article, '已复制绿意正文');

document.querySelectorAll('[data-copy-image]').forEach(button => {
  button.onclick = async () => {
    const status = button.parentElement.querySelector('.asset-status');
    try {
      // The Promise is created during the click to preserve user activation.
      const png = (async () => {
        const source = button.closest('.asset-card')?.querySelector('img')?.src;
        const response = await fetch(source?.startsWith('data:image/') ? source : button.dataset.copyImage);
        if (!response.ok) throw new Error('图片文件读取失败');
        const blob = await response.blob();
        if (blob.type === 'image/png') return blob;
        const bitmap = await createImageBitmap(blob);
        const canvas = document.createElement('canvas');
        canvas.width = bitmap.width;
        canvas.height = bitmap.height;
        canvas.getContext('2d').drawImage(bitmap, 0, 0);
        bitmap.close();
        return await new Promise((resolve, reject) => canvas.toBlob(
          value => value ? resolve(value) : reject(new Error('图片转换失败')), 'image/png'));
      })();
      await navigator.clipboard.write([new ClipboardItem({'image/png': png})]);
      status.textContent = '已复制图片文件，到公众号对应位置粘贴即可。';
      document.getElementById('status').textContent = status.textContent;
    } catch {
      status.textContent = '图片复制失败，请下载原图后在公众号上传。';
      document.getElementById('status').textContent = status.textContent;
    }
  };
});

// Offer a second path for local previews whose public image links are not live.
// Keep the copy controls and the preview-only profile link out of all fragments.
function addOfflineCopy() {
  const panel = document.getElementById('offline-copy');
  const buttons = [...document.querySelectorAll('[data-copy-image]')];
  const images = [...article.querySelectorAll('img')];
  if (!panel || !images.length || images.length !== buttons.length) return;
  const blocks = [...article.children].filter(el => !el.hasAttribute('data-account-footer'));
  const figures = blocks.filter(el => el.querySelector('img'));
  if (figures.length !== images.length || figures.some(el => el.tagName !== 'P' || el.textContent.trim())) return;
  const help = document.createElement('p');
  help.textContent = '博客尚未上线或配图导入失败时，按顺序逐段复制并粘贴。每张图上传成功后再粘贴下一段。';
  panel.append(help);
  let part = 0, index = 0, fragment = article.cloneNode(false);
  function addStep(label, action) {
    const step = document.createElement('button');
    step.textContent = label;
    step.style.margin = '0 6px 6px 0';
    step.onclick = action;
    panel.append(step);
  }
  function flush() {
    if (!fragment.childElementCount) return;
    const section = fragment, label = '正文 ' + (++part);
    addStep(label, () => copyRichText(section, '已复制' + label));
    fragment = article.cloneNode(false);
  }
  for (const block of blocks) {
    if (!block.querySelector('img')) {
      fragment.append(block.cloneNode(true), '\n');
      continue;
    }
    flush();
    const imageButton = buttons[index++];
    addStep('配图 ' + index, () => imageButton.click());
  }
  flush();
}
addOfflineCopy();
