// Limit the gallery integration test to the eight authored Foundations modules.
const fs=require('fs'),path=require('path');
const original=window.fetch.bind(window);
window.fetch=async function(input,options){
 if(String(input).includes('jss-review-index.json')){
  const index=JSON.parse(fs.readFileSync(path.join(__dirname,'../app/jss-review-index.json'),'utf8'));
  if(process.env.JSS_REVIEW_MODE==='models'){
   const models=JSON.parse(fs.readFileSync(path.join(__dirname,'../app/jss-model-index.json'),'utf8'));
   index.entries=index.entries.filter(e=>models.entries.some(m=>m.grade===e.grade&&m.folder===e.folder&&m.file===e.file));
  }else index.entries=index.entries.filter(e=>[7,8].includes(e.grade)&&e.folder==='pre-technical'&&/^1-/.test(e.file));
  index.version+='-'+(process.env.JSS_REVIEW_MODE||'pretech')+'-test';
  return new Response(JSON.stringify(index),{headers:{'Content-Type':'application/json'}});
 }
 return original(input,options);
};
