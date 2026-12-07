delete process.env.ELECTRON_RUN_AS_NODE;
const {spawnSync}=require('child_process'),path=require('path');
for(const script of ['test-chess.cjs','test-chess-integration.cjs']){
 const result=spawnSync('C:/Users/JOASH/Documents/Codex/jss-validation-runtime/electron.exe',[path.join(__dirname,script)],{stdio:'inherit'});
 if(result.status!==0)process.exit(result.status??1);
}
