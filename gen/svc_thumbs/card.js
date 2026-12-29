const {chromium}=require(process.env.PW);const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
const p=await b.newPage({viewport:{width:1280,height:880},deviceScaleFactor:1});
for(const f of fs.readdirSync('/tmp/tb').filter(f=>f.startsWith('_cv_'))){
 await p.goto('http://localhost:8765/'+f,{waitUntil:'networkidle'});await p.waitForTimeout(200);
 const ov=await p.evaluate(()=>{const c=document.querySelector('#c');const h=document.querySelector('h1');const low=document.querySelector('.low');const tg=document.querySelector('.tg');const ul=document.querySelector('ul');return [h.scrollWidth>h.clientWidth, Math.round(low.getBoundingClientRect().top-tg.getBoundingClientRect().bottom), [...document.querySelectorAll('li')].map(l=>{const r=document.createRange();r.selectNodeContents(l);return Math.round(r.getBoundingClientRect().width)}).join('/')]});
 console.log(f,JSON.stringify(ov));
 await p.locator('#c').screenshot({path:'/tmp/th/out/'+f.replace('_cv_','').replace('.html','.png')});}
await b.close();})();
