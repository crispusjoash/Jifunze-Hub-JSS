delete process.env.ELECTRON_RUN_AS_NODE;
const result=require('child_process').spawnSync('C:/Users/JOASH/Documents/Codex/jss-validation-runtime/electron.exe',[require('path').join(__dirname,'test-chess-context-loss.cjs')],{stdio:'inherit'});process.exit(result.status??1);
