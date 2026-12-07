// Code-drawn evidence for the specific visual exercises in the audit.
const fs=require('fs'),path=require('path'),sharp=require('E:/JifunzeHub/tools/svgr/node_modules/sharp');
const out=path.join(__dirname,'../art/web/cut');
const text=(x,y,s,size=22)=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="${size}" fill="#49345d">${s}</text>`;
const wrap=body=>`<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="600" viewBox="0 0 1000 600"><rect width="1000" height="600" rx="20" fill="#faf7ff"/>${body}</svg>`;
const line=(a,b,c,d)=>`<path d="M${a} ${b}L${c} ${d}" stroke="#6d5387" stroke-width="3" fill="none"/>`;
const feature={
 Mountain:'<path d="M25 176 130 35 235 176Z" fill="#a9a7bc"/><path d="m96 81 34-46 34 46-34-13Z" fill="white"/>',
 Lake:'<path d="M20 155q30-56 91-38t128-12v80H20Z" fill="#a8c6a0"/><ellipse cx="133" cy="153" rx="85" ry="31" fill="#85c8e3"/>',
 River:'<path d="M20 35h220v155H20Z" fill="#c1dbb5"/><path d="M130 35q-130 40 0 75t0 80" fill="none" stroke="#80c4e0" stroke-width="28"/>',
 Forest:[50,100,150,200].map((x,i)=>`<path d="M${x} 145v42" stroke="#9b7658" stroke-width="10"/><path d="M${x-35} 150l35-100 35 100Z" fill="${i%2?'#6b9f78':'#8bb88b'}"/>`).join(''),
 Desert:'<path d="M15 127q60-70 130 0t100 0v62H15Z" fill="#e2bd7c"/><path d="M15 160q100-80 230 0v30H15Z" fill="#edcf99"/><circle cx="195" cy="53" r="24" fill="#e4b74f"/>',
 Island:'<path d="M15 60h230v135H15Z" fill="#a3d9eb"/><ellipse cx="130" cy="144" rx="73" ry="30" fill="#e8d4a0"/><path d="M131 142q26-50 0-89" stroke="#9b7658" stroke-width="9" fill="none"/><path d="M131 53q-44-32-68 6 35-9 68-6 22-39 59-8-31-8-59 8 19-4 48 27-36-16-48-27Z" fill="#79a77c"/>'
};
async function save(key,body){await sharp(Buffer.from(wrap(body))).png().toFile(path.join(out,key+'.png'))}
(async()=>{
 let body='';Object.entries(feature).forEach(([name,shape],i)=>{body+=`<g transform="translate(${30+(i%3)*325} ${Math.floor(i/3)*290+5})"><rect width="300" height="275" rx="16" fill="white" stroke="#dfd3eb"/><g transform="translate(20 5)">${shape}</g>${text(150,248,name)}</g>`});await save('vd_ar_features',body);
 await save('vd_ar_travel','<path d="M35 70h930v470H35Z" fill="#bfe6f0"/><path d="M35 400q260-120 450 0t480-40v180H35Z" fill="#83c7dd"/><path d="M35 320q180-80 310 25L645 540H35Z" fill="#e5d2a0"/><path d="M530 262 720 75 915 262Z" fill="#a7b1bc"/><circle cx="180" cy="135" r="47" fill="#e7c36d"/><path d="m650 350 90 0-20 34h-50Z" fill="#a37968"/><path d="M696 350V269l62 69h-62" fill="#fff8ef"/>'+text(500,35,'Picture study: sea, shore and mountain',28));
 await save('vd_ar_market','<rect x="190" y="220" width="620" height="275" rx="8" fill="#ad8666"/><path d="M150 220 225 95h550l75 125Z" fill="#c5a1d8"/>'+[250,400,550,700].map((x,i)=>`<path d="M${x} 95v125" stroke="#f3e5b9" stroke-width="28"/>`).join('')+[0,1,2,3,4,5].map((v)=>`<circle cx="${260+v*92}" cy="280" r="30" fill="${v%2?'#d8ad57':'#8fbb8c'}"/>`).join('')+'<circle cx="115" cy="309" r="37" fill="#b88567"/><path d="M115 355v143m0-105 83-32m-83 138-38 61m38-61 39 61" stroke="#705e87" stroke-width="24" fill="none" stroke-linecap="round"/><circle cx="886" cy="306" r="35" fill="#a4775f"/><path d="M886 350v145m0-102-75-33m75 135-35 65m35-65 35 65" stroke="#769784" stroke-width="24" fill="none" stroke-linecap="round"/>'+text(500,47,'Picture study: buying fruit at a market',28));
 const sets=[
 {topic:5,points:[[0,0],[2,100]],xl:'Time (hours)',yl:'Distance (km)'},
 {topic:5,points:[[0,0],[2,100],[3,100]],xl:'Time (hours)',yl:'Distance (km)'},
 {topic:5,points:[[0,0],[2,100],[3,100],[5,0]],xl:'Time (hours)',yl:'Distance (km)'},
 {topic:5,points:[[0,0],[0.5,15]],xl:'Hours after 8:00 am',yl:'Distance (km)'},
 {topic:5,points:[[0,0],[0.5,15],[1,15]],xl:'Hours after 8:00 am',yl:'Distance (km)'},
 {topic:5,points:[[0,0],[0.5,15],[1,15],[2,0]],xl:'Hours after 8:00 am',yl:'Distance (km)'},
 {topic:6,points:[[0,0],[5,20]],xl:'Time (seconds)',yl:'Velocity (m/s)'},
 {topic:6,points:[[0,20],[10,20]],xl:'Time (seconds)',yl:'Velocity (m/s)'},
 {topic:6,points:[[0,0],[5,20],[15,20],[20,0]],xl:'Time (seconds)',yl:'Velocity (m/s)'},
 {topic:6,points:[[0,0],[8,20]],xl:'Time (seconds)',yl:'Velocity (m/s)'},
 {topic:6,points:[[0,15],[12,15]],xl:'Time (seconds)',yl:'Velocity (m/s)'},
 {topic:6,points:[[0,0],[4,12],[10,12],[12,0]],xl:'Time (seconds)',yl:'Velocity (m/s)'}];
 for(let i=0;i<sets.length;i++){const p=sets[i],maxX=Math.max(...p.points.map(p=>p[0])),maxY=Math.max(...p.points.map(p=>p[1]));let b=text(500,40,p.topic===5?'Distance–time graph':'Velocity–time graph',28);for(let j=0;j<=4;j++){const x=170+j*180,y=480-j*95;b+=line(x,100,x,480)+line(170,y,890,y)+text(x,515,String(Number((maxX*j/4).toFixed(3))),20)+text(122,y+7,String(Number((maxY*j/4).toFixed(2))),20)}b+=`<polyline points="${p.points.map(([x,y])=>(170+x/maxX*720)+','+(480-y/maxY*380)).join(' ')}" fill="none" stroke="#bd773e" stroke-width="6"/>`;for(const [x,y]of p.points)b+=`<circle cx="${170+x/maxX*720}" cy="${480-y/maxY*380}" r="7" fill="#bd773e"/>`;b+=text(530,562,p.xl,25)+`<text x="45" y="300" transform="rotate(-90 45 300)" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="24" fill="#49345d">${p.yl}</text>`;await save('vd_g9_graph_t'+p.topic+'_'+(i%6+1),b)}
 console.log('Generated 3 picture studies and 12 question-specific graphs');
})();
