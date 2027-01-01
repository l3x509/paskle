/* Facts the website pages show about each exam (names, question counts, chapters, topics), in the app's languages, taken from the app itself so the pages never drift from it.
   Usage: node tools/site-data.js > /tmp/site-data.json   (tools/make_pages.py runs it for you) */
const fs=require('fs'),path=require('path'),vm=require('vm');
const root=path.resolve(process.argv[2]||'.');
const html=fs.readFileSync(path.join(root,'app.html'),'utf8');
const js=html.match(/<script>\n([\s\S]*?)<\/script>/)[1];
const win={HHA:[],addEventListener(){}};const ctx={window:win,history:{pushState(){},replaceState(){},back(){}},localStorage:{getItem:()=>null,setItem(){}},document:{getElementById:()=>({setAttribute(){},querySelector:()=>({}),hidden:0}),querySelectorAll:()=>[],addEventListener(){},documentElement:{},body:{classList:{toggle(){}}}},confirm:()=>false,console};
vm.createContext(ctx);
for(const f of ['hha-a','hha-b','hha-c','hha-d','hha-map','cna-a','ma-cna','permit-a'])vm.runInContext(fs.readFileSync(path.join(root,'data',f+'.js'),'utf8'),ctx);
for(const l of ['fr','es','pt'])if(fs.existsSync(path.join(root,'data','i18n-'+l+'.js')))vm.runInContext(fs.readFileSync(path.join(root,'data','i18n-'+l+'.js'),'utf8'),ctx);
vm.runInContext(js.replace(/\nrender\(\);[\s\S]*$/,'\n')+'\n;globalThis.__X={TR,Q,GUIDES};',ctx);
const {TR,Q,GUIDES}=ctx.__X;const I=win.I18N||{};
const strip=s=>String(s).replace(/<[^>]+>/g,'');
const four=o=>({ht:strip(o.ht),en:strip(o.en),fr:strip((I.fr||{})[o.en]||o.en),es:strip((I.es||{})[o.en]||o.en),pt:strip((I.pt||{})[o.en]||o.en)});
const out={};
for(const [t,tr] of Object.entries(TR)){
  out[t]={soon:!!tr.soon,code:tr.code,name:four(tr.name),fact:tr.fact?four(tr.fact):null,
    questions:Q.filter(q=>q.t===t).length,exam:tr.exam||null,pass:tr.pass||null,
    chapters:GUIDES.filter(g=>g.t===t).map(g=>four(g.title)),
    topics:Object.values(tr.topics||{}).map(four)};
}
out.faq={permit:(win.PERMIT_FAQ||[]).length};
console.log(JSON.stringify(out,null,1));
