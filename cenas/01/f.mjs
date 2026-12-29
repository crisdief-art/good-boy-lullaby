import {open,get} from './shot.mjs';import {spawn} from 'child_process';import fs from 'fs';
const L=+process.argv[2],out=process.argv[3];const[b,p]=await open(''+L);
const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','tmp_'+out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<L*24;i++){const d=await get(p,i/24);if(!f.stdin.write(d))await new Promise(r=>f.stdin.once('drain',r));if(i%60==0)fs.writeFileSync('prog',''+i)}
f.stdin.end();await new Promise(r=>f.on('close',r));await b.close();fs.renameSync('tmp_'+out,out);
