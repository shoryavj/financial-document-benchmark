// Regenerate the fixed seven conditions in a new directory from the local pilot data.
const sharp=require('sharp'),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict')
const root=path.resolve(process.argv[2] || path.join(__dirname,'samples'))
const out=path.resolve(process.argv[3] || 'regenerated-v1')
const sha=x=>crypto.createHash('sha256').update(x).digest('hex')
const conditions=['original','gaussian-1','gaussian-2','gaussian-3','motion-3','motion-9','motion-15']
const unit=16777216
// Match the earlier study's Pillow 12.3 three-pass extended box filter.
function axis(data,tmp,w,h,ch,rad,vertical){
 const n=vertical?h:w,lines=vertical?w:h,step=vertical?w*ch:ch
 const k=Math.floor(rad),weight=Math.floor(Math.fround(unit/Math.fround(2*rad+1))),edge=Math.floor((unit-weight*(k*2+1))/2)
 for(let y=0;y<lines;y++){
  let offset=vertical?y*ch:y*w*ch
  for(let c=0;c<ch;c++){
   let start=offset+c, end=start+(n-1)*step, v=data[start]*(k+1)
   for(let a=1;a<=k;a++) v+=data[start+a*step]
   for(let j=start;j<=end;j+=step){
    let lo=data[Math.max(start,j-(k+1)*step)],hi=data[Math.min(end,j+(k+1)*step)]
    tmp[j]=Math.floor((v*weight+(lo+hi)*edge+unit/2)/unit)
    v+=hi-data[Math.max(start,j-k*step)]
   }
  }
 }
}
function transform(src,info,kind){
 let [family,value]=kind.split('-'),n=+value,passes=family==='gaussian'?3:1
 let a=Buffer.from(src),b=Buffer.allocUnsafe(a.length)
 let rad=(n-1)/2
 if(family==='gaussian'){
   const s=n*n/3,k=Math.floor((Math.sqrt(12*s+1)-1)/2)
   rad=Math.fround(k+(2*k+1)*(k*(k+1)-3*s)/(6*(s-(k+1)*(k+1))))
 }
 for(const vertical of family==='gaussian'?[false,true]:[false]){
  for(let i=0;i<passes;i++){
   axis(a,b,info.width,info.height,info.channels,rad,vertical);let tmp=a;a=b;b=tmp
  }
 }
 return a
}
async function generate(){
 const manifest=[]
 fs.mkdirSync(out)
 for(const type of fs.readdirSync(root).sort()){
  const dir=path.join(root,type)
  if(!fs.statSync(dir).isDirectory())continue
  const pages=fs.readdirSync(dir).filter(x=>/^page-\d+\.png$/.test(x)).sort((a,b)=>a.localeCompare(b,'en',{numeric:true}))
  if(!pages.length)continue
  for(const [i,page] of pages.entries()){
   assert.equal(page,'page-'+(i+1)+'.png')
   const bytes=fs.readFileSync(path.join(dir,page))
   const {data,info}=await sharp(bytes).raw().toBuffer({resolveWithObject:true})
   const {width,height,channels}=info
   assert(Math.min(width,height)>=15)
   for(const cond of conditions){
    const file=path.join(type,cond,page),dest=path.join(out,file)
    fs.mkdirSync(path.dirname(dest),{recursive:true})
    const raw=cond==='original'?data:transform(data,info,cond)
    if(cond==='original')fs.writeFileSync(dest,bytes)
    else await sharp(raw,{raw:{width,height,channels}}).png().toFile(dest)
    const check=await sharp(dest).raw().toBuffer({resolveWithObject:true})
    assert(check.data.equals(raw))
    assert.equal(check.info.width,width)
    assert.equal(check.info.height,height)
    manifest.push({file,width,height,sha256:sha(fs.readFileSync(dest))})
   }
  }
 }
 assert(manifest.length,'No numbered PNGs found')
 fs.writeFileSync(path.join(out,'manifest.json'),JSON.stringify(manifest,null,2)+'\n')
 console.log('Verified',manifest.length,'page images')
}
generate().catch(error=>{console.error(error);process.exitCode=1})
