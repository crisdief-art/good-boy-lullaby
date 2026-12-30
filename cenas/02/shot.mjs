import {createRequire} from 'module';const require=createRequire('/opt/node22/lib/node_modules/');import fs from 'fs';import {execSync} from 'child_process';
const pw=require(execSync('npm root -g').toString().trim()+'/playwright');
export const open=async(v='')=>{const b=await pw.chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('console',m=>console.log(m.text().slice(0,900)));p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://localhost:8123/index.html?v='+v);await p.waitForFunction('window.ready',null,{timeout:150000});return[b,p]};
export const get=async(p,t,m)=>Buffer.from((await p.evaluate(([t,m])=>window.draw(t,m),[t,m])).split(',')[1],'base64');
