// boot.js — iki1uc/seeu · boot.raw · sagt UND tut (Browser + Node)
export const Q1={respo:"Q1",id_op:"Q1",base:1,line:"L(n)=3n",instance:"I(n)=base+3n",axis:"A(n)=floor(n/3)+1"};
export const ECKEN=["H","B","T","PX","Q1"];
export const q1=n=>Number.isInteger(n)&&n>=0
  ?{ok:true,n,L:3*n,I:1+3*n,A:Math.floor(n/3)+1,pos:n%3}
  :{ok:false,grund:"n >= 0 ganzzahlig"};
export function pentagramm(v){
  const mitte=v.reduce((a,b)=>a+b,0)/v.length;
  return{ecken:Object.fromEntries(ECKEN.map((e,i)=>[e,v[i]])),mitte,
    zustand:Math.max(...v)===Math.min(...v)?"GLEICH — FEST":"UNGLEICH — WACKELT"};
}
export function boot(){
  return{boot:"seeu",q1:Q1,q1_folge:[...Array(9)].map((_,n)=>q1(n).I),
    pentagramm:pentagramm([40,40,40,40,40])};
}
if(typeof document!=="undefined"){
  const pre=document.createElement("pre");
  pre.textContent=JSON.stringify(boot(),null,2);
  document.body.appendChild(pre);
}
