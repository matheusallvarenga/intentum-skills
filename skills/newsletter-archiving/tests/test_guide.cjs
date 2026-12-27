// Exercita o script local em memória. Nenhum navegador ou acesso à rede.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html = fs.readFileSync(path.join(__dirname, '../docs/guia.html'), 'utf8');
const ids = {};
const events = {};
for (const [,id] of html.matchAll(/id="([^"]+)"/g)) {
  assert.ok(!ids[id]);
  ids[id] = {value:'universal',checked:false,
    addEventListener(k,f){events[k]=f},
    replaceChildren(){this.children=[]},
    append(x){this.children.push(x.textContent)}};
}
const document = { getElementById:id=>ids[id], createElement:()=>({}) };
const source = html.match(/<script>([\s\S]*?)<\/script>/)[1];
vm.runInNewContext(source, {document,setTimeout:f=>f()});
let count=0;
for(const [profile,folder] of Object.entries({universal:'Newsletters/',custom:'Leituras/Boletins/',infinityos:'persons/'})){
  ids.profile.value = profile;
  for(let mask=0; mask<16;mask++){
    ['picture','video','ideas','offline'].forEach((k,i)=>ids[k].checked=Boolean(mask & (1<<i)));
    events.change();
    assert.ok(ids.note.textContent.startsWith(folder));
    assert.equal(ids.pdf.textContent.split('/').length,(mask&3)?3:2);
    assert.equal(ids.resources.children.some(x=>x.endsWith('.vtt')), Boolean(mask&2));
    assert.equal(ids.resources.children.some(x=>x.endsWith('.jpg')), Boolean(mask&1));
    assert.equal(ids.origin.textContent.includes('Híbrida'), Boolean(mask&4));
    assert.equal(ids.decision.textContent.includes('Parcial'), Boolean(mask&8));
    assert.ok(ids.prompt.textContent.includes(profile));
    count++;
  }
}
assert.equal(typeof events.reset,'function');
console.log(count, 'combinações do guia verificadas');
