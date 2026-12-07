// Ten bounded settings built on the existing MIT js-chess-engine 2.4.6 engine.
// Completed iterations are published so the UI can cancel a long search and
// still use the strongest completed answer. chess.js validates every played move.
import {Game} from 'js-chess-engine';
const SETTINGS=[null,[1,90,180,0],[1,130,90,1],[2,180,55,1],[2,260,25,2],[3,420,12,2],[3,650,0,3],[4,900,0,3],[4,1300,0,4],[5,1900,0,4],[6,2600,0,4]];
self.onmessage=({data})=>{
 try{
  const level=Math.max(1,Math.min(10,Number(data.level)||3)),[maximum,budget,randomness,quiescence]=SETTINGS[level],game=new Game(data.fen),start=performance.now();let completed=null,previous=0,totalNodes=0;
  for(let depth=1;depth<=maximum;depth++){
   const elapsed=performance.now()-start;if(completed&&(elapsed>=budget||previous*2>budget-elapsed))break;
   const before=performance.now(),result=game.ai({level:Math.ceil(level/2),play:false,analysis:true,ttSizeMB:8,randomness,depth:{base:depth,extended:0,check:true,quiescence}});previous=performance.now()-before;
   const [from,to]=Object.entries((result.bestScore>990000&&result.analysis?.length?result.analysis[0].move:result.move)||{})[0]||[];if(!from||!to)break;totalNodes+=result.nodesSearched||0;
   completed={from:from.toLowerCase(),to:to.toLowerCase(),promotion:'q',depth,nodes:totalNodes,searchMilliseconds:Math.round(performance.now()-start)};
   self.postMessage({id:data.id,kind:data.kind,provisional:true,move:completed});
   if(Math.abs(result.bestScore||0)>990000)break;
  }
  self.postMessage({id:data.id,kind:data.kind,move:completed});
 }catch(error){self.postMessage({id:data.id,kind:data.kind,error:String(error)})}
};

self.postMessage({ready:true});
