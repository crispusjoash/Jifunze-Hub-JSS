// Preserve the recovered PNG bytes and mip ordering while avoiding 54 HTTP reads.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const directory=path.resolve(__dirname,'../app/chess/assets/titans/cubemaps/frosted'),faces=['px','nx','py','ny','pz','nz'];
const hash=bytes=>crypto.createHash('sha256').update(bytes).digest('hex');
const pack={format:'chess-titans-cube-png-v1',name:'frosted',faceOrder:faces,mipLevels:9,sourceInventory:{aurora:6,checker:54,frosted:54,stars:6,totalDecodedFaceMips:120},levels:[]},checks=[];
for(let level=0;level<9;level++){
 const images=faces.map(face=>{
  const file=face+(level?'-mip'+level:'')+'.png',bytes=fs.readFileSync(path.join(directory,file));
  if(bytes.subarray(0,8).toString('hex')!=='89504e470d0a1a0a')throw Error('Not PNG: '+file);
  const width=bytes.readUInt32BE(16),height=bytes.readUInt32BE(20);if(width!==(256>>level)||height!==width)throw Error('Wrong mip dimensions: '+file);
  const record={face,width,height,sha256:hash(bytes),data:'data:image/png;base64,'+bytes.toString('base64')};
  const decoded=Buffer.from(record.data.slice('data:image/png;base64,'.length),'base64');if(!decoded.equals(bytes)||hash(decoded)!==record.sha256)throw Error('Pack changed PNG bytes: '+file);
  checks.push({file,level,width,height,bytes:bytes.length,sha256:record.sha256,byteIdentical:true});return record;
 });pack.levels.push(images);
}
const output=path.join(directory,'packed.json');fs.writeFileSync(output,JSON.stringify(pack));
const report={status:'PASS',packedFaceMips:checks.length,networkRequestsBefore:54,networkRequestsAfter:1,packBytes:fs.statSync(output).size,packSha256:hash(fs.readFileSync(output)),checks};
const out=path.resolve(__dirname,'../test_screenshots/chess-native-assets');fs.mkdirSync(out,{recursive:true});fs.writeFileSync(path.join(out,'cube-pack-validation.json'),JSON.stringify(report,null,2));console.log('CUBE PACK PASS',checks.length,'byte-identical face/mips;',report.packBytes,'bytes');
