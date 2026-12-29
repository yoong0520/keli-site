const {chromium}=require(process.env.PW);const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
const p=await b.newPage({viewport:{width:900,height:620},deviceScaleFactor:2});
for(const f of fs.readdirSync('/tmp/tb').filter(f=>f.startsWith('_mk_'))){
 await p.goto('http://localhost:8765/'+f,{waitUntil:'networkidle'});await p.waitForTimeout(300);
 await p.locator('#cap').screenshot({path:'/tmp/th/'+f.replace('_mk_','').replace('.html','.png')});}
await b.close();})();
