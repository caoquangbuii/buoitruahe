/* Hình minh họa SVG tự vẽ. Mỗi hàm nhận [màu chính, màu đậm, màu nền] và trả về nội dung SVG 200×200. */
const COLORS = [["#a9d18e","#3f8239","#eff6e7"],["#f9a8c4","#d9487d","#fdeaf1"],["#8fd3c8","#2a8f83","#e4f6f3"],["#f2c48d","#b9772f","#fdf2e3"],["#9cc4f5","#3b78c4","#e8f1fd"],["#aab2c5","#4b5570","#eef0f5"]];
const R = (x,y,w,h,f,r=4,e="") => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${e}/>`;
const C = (x,y,r,f,e="") => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${e}/>`;
const P = (d,f,e="") => `<path d="${d}" fill="${f}" ${e}/>`;
const L = (d,c,w=4) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const G = (t,s) => `<g transform="${t}">${s}</g>`;
const rep = (n,f) => Array.from({length:n},(_,i)=>f(i)).join("");
const MIX = ["#a9d18e","#f9a8c4","#8fd3c8","#f7d27a","#9cc4f5","#f2a07b"];
const penShape = (a,b) => R(-8,-62,16,92,a,6)+R(-8,-62,16,20,b,6)+P("M-8 30h16l-5 18h-6z","#fff")+P("M-3 48h6l-3 9z",b)+R(6,-56,4,34,b,2);
const mk = (a,b) => R(-11,-58,22,80,"#fff",5)+R(-11,-58,22,36,a,5)+R(-11,-8,22,8,a,0)+P("M-8 22h16l-3 14h-10z",b)+P("M-4 36h8v8l-8 5z",a);
const DRAW = {
  envelope:(a,b)=>G("rotate(-6 100 100)",R(34,58,132,92,"#fff",6,`stroke="${b}" stroke-width="3"`)+P("M36 62l64 50 64-50z",a,`stroke="${b}" stroke-width="3" stroke-linejoin="round"`)+L("M38 146l44-42M162 146l-44-42",b,2)+P("M100 122c-16-11-9-24 0-15 9-9 16 4 0 15z","#ef6f7f")),
  bookmark:(a,b)=>["#f7d27a",a,"#f9a8c4"].map((f,i)=>G(`rotate(${(i-1)*13} 100 190)`,R(82,42,36,118,f,6)+C(100,54,5,"#fff")+L("M100 54q-4-18 6-26",b,3)+C(100,92,12,"#fff")+C(96,90,1.8,"#333")+C(104,90,1.8,"#333")+L("M96 95q4 4 8 0","#333",1.5)+L("M91 120h18M91 132h18M91 144h12","#ffffffcc",3))).join(""),
  binder:(a,b)=>G("rotate(-8 100 100)",R(62,42,92,120,b,6)+R(54,38,92,120,a,6)+R(54,38,18,120,b,6)+R(88,62,42,26,"#fff",3))+rep(4,i=>L(`M50 ${66+i*26}q-10-8 0-12`,"#8a8fa0",4)),
  paper:(a,b)=>G("rotate(9 100 100)",R(62,38,86,120,a,3))+R(54,42,90,122,"#fff",3,`stroke="${a}" stroke-width="2"`)+rep(6,i=>C(64,58+i*18,3.5,a))+rep(7,i=>L(`M78 ${62+i*14}h54`,a,2)),
  coil:(a,b)=>rep(4,k=>G(`translate(${k*30-6} 0) rotate(8 60 100)`,R(52,34,10,132,MIX[k],5)+rep(11,i=>L(`M50 ${42+i*12}q14-6 16 4`,b,3)))),
  punch:(a,b)=>R(38,120,124,24,b,8)+P("M48 118V92q0-22 24-22h72q14 0 14 14v34z",a)+R(58,58,84,18,b,9)+rep(4,i=>C(66+i*23,132,5,"#fff")),
  tabs:(a,b)=>rep(5,i=>R(46+i*4,46+i*22,104,30,MIX[i],3)+R(46+i*4,46+i*22,20,30,"#ffffff88",3)),
  album:(a,b)=>P("M28 62l48-14v96l-48 14z",b)+P("M76 48l48 14v96l-48-14z",a)+P("M124 62l48-14v96l-48 14z",b)+G("rotate(-6 100 100)",R(84,74,30,38,"#fff",2)+R(88,78,22,22,"#f7d27a",1))+R(134,72,26,32,"#fff",2)+R(38,82,26,32,"#fff",2),
  pen:(a,b)=>G("translate(82 100) rotate(28) scale(1.15)",penShape(a,b))+G("translate(126 104) rotate(28) scale(1.15)",penShape("#fff",b)),
  fountain:(a,b)=>G("translate(100 98) rotate(40) scale(1.3)",R(-8,-62,16,60,b,8)+R(-9,-6,18,8,"#f7d27a",2)+R(-7,2,14,22,a,3)+P("M-7 24h14l-7 26z","#f7d27a")+L("M0 34v14","#8a6a1f",1.5)),
  ink:(a,b)=>rep(4,i=>G(`translate(${50+i*33} ${100+(i%2)*8})`,R(-10,-44,20,88,"#fff",6,`stroke="${b}" stroke-width="2"`)+R(-7,-14,14,55,a,4)+R(-10,-52,20,12,b,3))),
  pencil:(a,b)=>G("translate(96 100) rotate(35) scale(1.25)",R(-8,-56,16,84,a,2)+R(-8,-64,16,12,"#f9a8c4",4)+R(-8,-54,16,6,"#c8ccd6",0)+P("M-8 28h16l-8 24z","#f5dcb5")+P("M-3 43h6l-3 9z","#444"))+C(148,140,16,b)+C(148,140,6,"#fff"),
  penset:(a,b)=>rep(6,i=>G(`translate(${40+i*24} 102)`,penShape(MIX[i],"#6b7285")))+R(24,112,152,40,"#ffffffcc",5,`stroke="${a}" stroke-width="2"`),
  marker:(a,b)=>G("translate(84 104) rotate(24) scale(1.25)",mk(a,b))+L("M112 156q22-14 50-4",a,12),
  markers:(a,b)=>rep(6,i=>G(`translate(${36+i*26} 104) scale(1.05)`,mk(MIX[i],"#6b7285")))+R(20,118,160,40,b,6)+R(20,118,160,10,a,4),
  brushes:(a,b)=>rep(5,i=>G(`translate(${100+(i-2)*22} 104) rotate(${(i-2)*9})`,R(-4,-10,8,72,MIX[i],4)+R(-6,-26,12,20,"#c8ccd6",2)+P("M-7-26q0-24 7-34q7 10 7 34z",b))),
  palette:(a,b)=>P("M100 40c44 0 72 26 72 58 0 24-22 26-34 24-14-2-20 8-14 18 6 12-6 20-24 20-42 0-72-26-72-60s30-60 72-60z","#d9a873")+[[66,82],[92,64],[126,68],[148,92],[60,112],[82,136]].map(([x,y],i)=>C(x,y,10,MIX[i])).join("")+G("translate(126 118) rotate(-42)",R(-4,-60,8,70,b,4)+P("M-6 10h12l-6 24z",a)),
  notebook:(a,b)=>R(60,36,92,130,b,6)+R(54,34,92,130,a,6)+R(74,58,52,30,"#fff",3)+L("M82 68h36M82 78h24",b,3)+rep(8,i=>L(`M48 ${46+i*15}h14`,"#8a8fa0",4)),
  note:(a,b)=>G("rotate(-10 100 100)",R(46,50,84,84,MIX[3],2))+G("rotate(5 100 100)",R(66,62,84,84,a,2)+P("M150 122v24h-24z","#ffffff99")+L("M80 84h54M80 98h54M80 112h32",b,3)),
  block:(a,b)=>P("M40 86l60-28 62 28-60 30z","#f3dcb8")+P("M40 86v44l62 32v-46z","#d9b37d")+P("M162 86v44l-60 32v-46z","#c49a60")+rep(4,i=>L(`M42 ${96+i*9}l60 30 58-28`,"#b98d52",1)),
  folder:(a,b)=>P("M38 62h44l10 12h70v78H38z",b)+rep(3,i=>R(50+i*4,56+i*6,100,70,["#fff","#f7f7fb","#fff"][i],2,`stroke="${a}" stroke-width="1"`))+P("M32 84h136l-8 70H40z",a)+R(86,112,28,14,"#fff",7),
  clipboard:(a,b)=>R(50,42,100,124,a,8)+R(60,60,80,96,"#fff",3)+R(78,34,44,20,b,6)+C(100,40,4,"#fff")+rep(5,i=>L(`M72 ${78+i*14}h${i%2?40:56}`,a,3)),
  pouch:(a,b)=>P("M34 78q0-12 12-12h108q12 0 12 12v52q0 16-16 16H50q-16 0-16-16z",a)+L("M40 84h118",b,5)+R(150,82,10,24,"#f7d27a",4)+C(82,118,8,"#fff")+C(104,118,8,"#fff")+G("translate(78 66) rotate(-6)",R(-5,-30,10,34,MIX[2],3))+G("translate(100 66)",R(-5,-36,10,40,MIX[4],3)),
  clips:(a,b)=>rep(6,i=>G(`translate(${56+(i%3)*44} ${72+Math.floor(i/3)*56})`,P("M-18 14l6-24h24l6 24z",MIX[i])+L("M-7-10v-14h14v14","#8a8fa0",3))),
  stand:(a,b)=>G("rotate(-6 100 90)",R(56,34,88,104,"#4b5570",8)+R(62,40,76,92,a,3))+P("M44 142h112l10 18H34z",b),
  pencup:(a,b)=>[-30,-12,8,28].map((x,i)=>G(`translate(${100+x} 74) rotate(${x/3})`,R(-6,-42,12,80,MIX[i],4)+P("M-6-42h12l-6-14z","#f5dcb5"))).join("")+P("M56 88h88l-8 76H64z",a)+R(52,82,96,12,b,5)+C(100,128,14,"#ffffffaa"),
  cloth:(a,b)=>P("M34 60q66-22 132 0v84q-66 22-132 0z","#fff")+rep(4,i=>P(`M${42+i*32} 52h14v104h-14z`,a,'opacity=".55"'))+rep(3,i=>R(34,68+i*28,132,12,a,0,'opacity=".55"')),
  lamp:(a,b)=>L("M78 154L62 98l44-38",b,7)+G("rotate(28 116 66)",P("M92 52h40l18 34H78z",a)+R(100,42,24,12,b,4))+P("M92 100l-22 54h96z","#f7d27a55")+R(48,152,64,12,b,6),
  shelf:(a,b)=>R(36,92,128,8,"#c08a4e",2)+R(36,150,128,8,"#c08a4e",2)+R(36,54,8,112,"#d9a873",2)+R(156,54,8,112,"#d9a873",2)+rep(4,i=>R(54+i*14,56+i%2*6,12,36-i%2*6,MIX[i],1))+P("M126 74h20l-4 18h-12z",a)+C(136,66,11,"#7fbf8f")+R(56,120,34,30,b,3)+rep(3,i=>R(106+i*13,114,11,36,MIX[i+2],1)),
  board:(a,b)=>R(32,48,136,102,"#b9772f",6)+R(40,56,120,86,"#e9c594",2)+G("rotate(-5 74 88)",R(52,68,38,38,"#fff",1))+G("rotate(6 126 90)",R(104,70,40,30,a,1))+R(70,112,54,20,MIX[3],1)+C(72,70,4,b)+C(124,72,4,"#d9487d"),
  eraser:(a,b)=>C(68,84,28,"#f2a07b")+P("M66 58q8-14 20-12-2 12-20 12z","#7fbf8f")+C(134,92,28,"#ef6f7f")+P("M116 72q18-12 36 0l-18 8z","#7fbf8f")+rep(5,i=>C(120+i*7,92+(i%2)*9,2,"#fff"))+P("M62 158a40 40 0 0 0 80 0z","#7fbf8f")+P("M70 158a32 32 0 0 0 64 0z","#ef6f7f"),
  ruler:(a,b)=>P("M44 156V48l108 108z",a,'opacity=".85"')+P("M66 134V102l32 32z","#fff")+G("rotate(-45 116 82)",R(56,70,120,24,"#f7d27a",3)+rep(11,i=>L(`M${64+i*10} 70v${i%5?7:12}`,"#8a6a1f",2))),
  stapler:(a,b)=>P("M40 98q4-30 36-30h76q14 0 14 14v8z",a)+P("M44 104h120v10H44z","#c8ccd6")+R(36,132,132,16,b,8)+P("M40 98l10 36h16L56 96z",b),
  tape:(a,b)=>rep(3,i=>{const x=64+i*36,y=i%2?122:88;return C(x,y,32,MIX[i+(a==="#a9d18e"?0:1)])+C(x,y,20,"#fff")+C(x,y,14,b,'opacity=".25"')}),
  scissors:(a,b)=>G("rotate(24 100 100)",P("M95 110L88 36q12 4 14 14l4 60z","#c8ccd6")+P("M105 110l7-74q-12 4-14 14l-4 60z","#aeb4c2")+C(82,136,17,"none",`stroke="${b}" stroke-width="10"`)+C(118,136,17,"none",`stroke="${a}" stroke-width="10"`)+C(100,106,4,"#666")),
  wallet:(a,b)=>R(58,38,92,126,b,10)+R(50,36,92,126,a,10)+R(50,36,14,126,b,6)+R(122,84,34,28,b,8)+C(134,98,6,"#f7d27a")+L("M74 48h58M74 150h58","#ffffff99",2),
  sleeve:(a,b)=>rep(3,i=>G(`rotate(${(i-1)*14} 100 170)`,R(66,46,68,104,"#ffffffcc",5,`stroke="${b}" stroke-width="2"`)+R(74,62,52,80,MIX[i],3)+C(100,98,14,"#ffffffaa"))),
  sticker:(a,b)=>C(66,72,27,"#fff")+P("M66 92C40 74 50 52 66 64c16-12 26 10 0 28z","#ef6f7f")+C(136,76,30,"#fff")+P("M136 54l7 15 16 2-12 11 3 16-14-8-14 8 3-16-12-11 16-2z","#f7d27a")+C(72,138,29,"#fff")+C(72,138,21,a)+C(65,134,3,"#333")+C(79,134,3,"#333")+L("M66 143q6 6 12 0","#333",2)+C(138,138,27,"#fff")+rep(5,i=>C(138+13*Math.cos(i*1.257),138+13*Math.sin(i*1.257),9,b))+C(138,138,7,"#f7d27a"),
  charm:(a,b)=>L("M100 34v22","#8a8fa0",3)+C(100,34,12,"none",'stroke="#8a8fa0" stroke-width="4"')+C(74,72,18,a)+C(126,72,18,a)+C(100,104,46,a)+C(84,98,5,"#333")+C(116,98,5,"#333")+C(100,114,12,"#fff")+C(100,110,4,b)+C(74,72,8,"#fff")+C(126,72,8,"#fff"),
  card:(a,b)=>G("rotate(-8 100 100)",R(44,60,112,84,"#fff",4,`stroke="${a}" stroke-width="2"`)+L("M100 134V96",b,3)+rep(5,i=>C(100+14*Math.cos(i*1.257-1.57),86+14*Math.sin(i*1.257-1.57),10,a))+C(100,86,8,"#f7d27a")+P("M100 122q16-14 24-6-8 14-24 6z","#7fbf8f")),
  house:(a,b)=>R(56,90,88,70,a,2)+P("M44 94l56-48 56 48z",b)+R(90,120,24,40,"#fff",2)+R(66,102,18,18,"#fff",2)+R(120,102,16,18,"#fff",2)+R(124,50,12,28,b,1),
  gift:(a,b)=>R(46,88,108,74,a,4)+R(38,70,124,24,b,4)+R(90,70,20,92,"#f7d27a",0)+P("M100 70C70 72 58 40 78 38q16 0 22 32z","#f7d27a")+P("M100 70c30 2 42-30 22-32q-16 0-22 32z","#f2b84b"),
  fan:(a,b)=>rep(7,i=>G(`rotate(${(i-3)*18} 100 152)`,P("M100 152L86 48h28z",i%2?a:"#fff",`stroke="${b}" stroke-width="1.5"`)))+C(100,150,7,b),
  flower:(a,b)=>rep(5,i=>C(100+34*Math.cos(i*1.257-1.57),98+34*Math.sin(i*1.257-1.57),27,a))+rep(5,i=>L(`M100 98L${100+30*Math.cos(i*1.257-1.57)} ${98+30*Math.sin(i*1.257-1.57)}`,"#ffffffaa",3))+C(100,98,16,"#f7d27a"),
  bow:(a,b)=>P("M100 98L42 60q-10 38 0 78z",a)+P("M100 98l58-38q10 38 0 78z",a)+P("M96 104l-24 58 18-6 12 14z",b)+P("M104 104l24 58-18-6-12 14z",b)+R(86,82,28,32,b,8),
  tote:(a,b)=>L("M74 80V60q0-24 26-24t26 24v20",b,6)+P("M48 76h104l10 88H38z",a)+C(100,122,18,"#ffffffaa"),
  bag:(a,b)=>L("M82 50q0-18 18-18t18 18",b,6)+R(50,46,100,116,a,24)+R(64,100,72,48,b,10)+L("M72 114h56","#fff",3)+R(42,96,12,46,b,5)+R(146,96,12,46,b,5)+C(100,74,12,"#fff"),
};
function art(name, color, label) {
  if (!DRAW[name]) return `<img src="${name}" alt="${label}" loading="lazy">`;
  const [a,b,bg] = COLORS[color];
  return `<svg viewBox="0 0 200 200" role="img" aria-label="${label}"><rect width="200" height="200" fill="${bg}"/><ellipse cx="100" cy="170" rx="66" ry="7" fill="${b}" opacity=".12"/>${DRAW[name](a,b)}</svg>`;
}
/* Hình không nền, dùng trong banner */
const cut = (name,color,x,y,s,rot=0) => `<g transform="translate(${x} ${y}) scale(${s}) rotate(${rot} 100 100)">${DRAW[name](COLORS[color][0],COLORS[color][1])}</g>`;
