const test=require('node:test');const fs=require('node:fs');test('formats report',()=>{fs.writeFileSync('debug-output.log','trace\n');});
