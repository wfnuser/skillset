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

document.getElementById('copy').onclick = async () => {
  const content = document.getElementById('article');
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
  const text = content.innerText;
  const result = external
    ? `已复制正文；${external} 张外链图片仍需微信导入，失败时用下方单图复制。`
    : '已复制绿意正文';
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
};

document.querySelectorAll('[data-copy-image]').forEach(button => {
  button.onclick = async () => {
    const status = button.parentElement.querySelector('.asset-status');
    try {
      // The Promise is created during the click to preserve user activation.
      const png = (async () => {
        const response = await fetch(button.dataset.copyImage);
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
    } catch {
      status.textContent = '图片复制失败，请下载原图后在公众号上传。';
    }
  };
});
