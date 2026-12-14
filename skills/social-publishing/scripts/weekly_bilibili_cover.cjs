// Render the existing weekly cover's typography on a landscape canvas.
// Usage: node weekly_bilibili_cover.cjs <carousel/index.html> <cover-16x9.png>
// Requires playwright with Chromium and mathjax-full 3.x.
const { readFile, mkdir } = require('node:fs/promises');
const { resolve, dirname } = require('node:path');
const { chromium } = require('playwright');

async function main(input, output) {
  if (!input || !output || !output.endsWith('.png')) {
    throw Error('Supply the weekly carousel HTML and a destination PNG.');
  }
  const source = await readFile(input, 'utf8');
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined });
  try {
    const page = await browser.newPage({viewport: {width:1280, height:720}, deviceScaleFactor:1.5});
    await page.route('**/*', route => route.abort());
    await page.setContent(`<!doctype html><html lang="zh-CN"><meta charset="utf-8">
      <style>
      * {box-sizing:border-box}
      body {margin:0; background:#f8f7f2; color:#1d1d1d}
      .weekly-cover {display:flex; flex-direction:column; align-items:center; justify-content:center;
        width:100vw; height:100vh; -webkit-font-smoothing:auto; -moz-osx-font-smoothing:auto}
      .line {width:max-content; white-space:nowrap; margin:0; font-kerning:normal}
      .series {font:500 30px/1.2 -apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif;
        color:#77736c; letter-spacing:.105em}
      .formula {margin:58px 0 45px; font:400 94px/1.18 "Times New Roman",serif; letter-spacing:-.025em}
      .formula mjx-container, .formula svg {display:block!important; margin:0!important; vertical-align:0!important}
      .subtitle {font:400 45px/1.45 "Songti SC","Noto Serif CJK SC","STSong",serif; color:#333}
      </style><main class="weekly-cover"><div class="stack"><header class="series line"></header>
      <h1 class="formula line"></h1><p class="subtitle line"></p></div></main></html>`);
    // Read just the three visible fields. Never run scripts from the input document.
    await page.evaluate(html => {
      const cover = new DOMParser().parseFromString(html,'text/html').querySelector('.weekly-cover');
      for (const field of ['series','formula','subtitle']) {
        const value=cover?.querySelector('.cover-'+field)?.textContent.trim();
        if (!value) throw Error('Missing weekly cover field: '+field);
        document.querySelector('.'+field).textContent = value;
      }
      window.MathJax={svg:{fontCache:'local'}};
    },source);
    await page.addScriptTag({path:require.resolve('mathjax-full/es5/tex-svg.js')});
    const dimensions=await page.evaluate(async()=>{
      await window.MathJax.startup.promise;
      await document.fonts.ready;
      const root=document.querySelector('.weekly-cover');
      if (!root.querySelector('mjx-container svg') || root.querySelector('[data-mjx-error]')) {
        throw Error('The approved cover formula could not be typeset.');
      }
      if (getComputedStyle(root).webkitFontSmoothing !== 'auto') throw Error('Unexpected font smoothing');
      for (const el of root.querySelectorAll('.line')) {
        let px=parseFloat(getComputedStyle(el).fontSize);
        if (el.offsetWidth > 1030) el.style.fontSize=(px*1030/el.offsetWidth)+'px';
      }
      return [...root.querySelectorAll('.series,.formula svg,.subtitle')].map(el=>{
        const {left,top,width,height,right,bottom}=el.getBoundingClientRect();
        if (left<94 || right>1186 || top<55 || bottom>665 || width<1 || height<1) {
          throw Error('Cover text falls outside the landscape safe area.');
        }
        return [left,top,width,height].map(Math.round);
      });
    });
    await mkdir(dirname(resolve(output)),{recursive:true});
    await page.screenshot({path:resolve(output),type:'png',animations:'disabled'});
    console.log('1920x1080',dimensions);
  } finally {
    await browser.close();
  }
}

main(...process.argv.slice(2)).catch(e=>{console.error(e);process.exitCode=1;});
