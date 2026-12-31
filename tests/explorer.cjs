// Optional: run with Node. Test calculation and control logic without downloading a browser.
const fs = require('node:fs'),vm=require('node:vm'), assert=require('node:assert/strict');
const html=fs.readFileSync('explore.html','utf8');
const controls={}, Option=class{constructor(label,value){this.value=String(value)}};
for (let [,id] of html.matchAll(/id="([^"]+)"/g)){
 const first=html.split('id="'+id+'">')[1]?.match(/^<option value="([^"]*)"/)?.[1]??'';
 controls[id]={value:first,set selectedIndex(idx){this.value=first;},addEventListener(_,cb){this.change=cb},
 replaceChildren(...opts){this.value=opts[0].value}};
}
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],
 {document:{getElementById:id=>controls[id]},Option});
function pick(key,value){let e=controls[key];e.value=value;e.change()}
function check(target){assert.equal(controls.estimate.textContent,target)}
check('+0.964');assert.ok(controls.chart.innerHTML.includes('−0.007'));
pick('center','2');check('+0.868');assert.ok(controls.chart.innerHTML.includes('+0.033'));
pick('rule','pooled');check('+1.144');assert.ok(controls.center.disabled);
pick('rule','batch');check('+0.937');
pick('rule','donor');pick('omit','13');check('+0.829');
controls.reset.onclick();check('+0.964');
pick('scope','early');check('+0.377');pick('scope','late');check('+0.276');
pick('scope','shift');check('−0.101');
for(let s of ['all','early','late','shift']){
 for(let r of ['donor','batch','pooled'])for(let n of ['','11','13','14','16'])for(let j of ['1','2']){
 controls.reset.onclick();pick('scope',s);pick('rule',r);pick('omit',n);pick('center',j);
 for (let id of ['chart','body','lout']) assert.ok(!/NaN|undefined|Infinity/.test(controls[id].innerHTML));
 for (let f of controls.chart.innerHTML.matchAll(/left:([\d.-]+)%;width:([\d.-]+)%/g)) assert.ok(+f[1]>=0 && +f[1]+ +f[2]<=100)
}}
console.log('Explorer control calculations verified. DOM stub only.')
