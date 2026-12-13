const { chromium } = require('C:/projects/orbit/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args:['--force_low_power_gpu','--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport:{width:1320,height:420}, deviceScaleFactor:2 });
  await p.goto('http://localhost:8731/', { waitUntil:'load' });
  await p.waitForTimeout(600);
  await p.locator('.hero').screenshot({ path:'C:/Users/adity/repos/_gh-profile/lab/hero/out.png' });
  await b.close();
  console.log('captured');
})().catch(e=>{console.error(e.message);process.exit(1)});
