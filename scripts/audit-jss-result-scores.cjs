// Check recorded scoring against the play-through's known answer selections.
// This checks scoring behaviour, not the factual accuracy of an answer key.
const fs=require('fs'),path=require('path'),vm=require('vm');
const root=path.resolve(__dirname,'..'),out=path.join(root,'test_screenshots/o');
const subjects=vm.runInNewContext(fs.readFileSync(path.join(root,'app/engine.js'),'utf8').match(/const SUBJECTS = (\[[\s\S]*?\]);/)[1]);
const run=JSON.parse(fs.readFileSync(path.join(out,'full-run-2026-11-26.json'),'utf8'));
const report={modules:0,quizzes:0,assessments:0,issues:[],unreadableResults:[],scope:'Completed PASS records only; compared with the deliberate wrong answers in tests/play-jss.js'};
for(const record of run.records.filter(r=>r.status==='PASS')){
 report.modules++;
 const mod=JSON.parse(fs.readFileSync(path.resolve(root,'app',subjects[record.subject].base,record.file),'utf8'));
 for(const [key,text] of record.result.out){
  if(key==='assessment'){
   const n=mod.assessment.questions.length;
   const wrong=[1,6].filter(i=>i<n).length;
   const expected=Math.round(100*(n-wrong)/n);
   const match=String(text).match(/\|\s*(\d+)%/);
   if(!match){report.unreadableResults.push({id:record.id,key,text});continue;}
   report.assessments++;
   if(+match[1]!==expected)report.issues.push({id:record.id,key,expected:expected+'%',actual:match[1]+'%',questions:n});
   if(!/Outcome/.test(text))report.issues.push({id:record.id,key,issue:'No outcome heading in recorded assessment summary'});
  }else if(String(text).includes(' => ')&&/results \d+ \/ \d+/.test(text)){
   const match=String(text).match(/results (\d+) \/ (\d+)/),total=+match[2];
   const expected=total-(key.startsWith('t1:')&&total>1?1:0);
   report.quizzes++;
   if(+match[1]!==expected)report.issues.push({id:record.id,key,expected,actual:+match[1],total});
  }
 }
}
report.status=report.issues.length||report.unreadableResults.length?'REVIEW':'PASS';
fs.writeFileSync(path.join(out,'result-score-audit.json'),JSON.stringify(report,null,2));
console.log(JSON.stringify(report,null,2));
