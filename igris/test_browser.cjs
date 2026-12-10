/* Exercise the shipped browser bundle in a disposable studio. */
const assert = require('node:assert/strict');
const {spawn} = require('node:child_process');
const {mkdtemp, rm} = require('node:fs/promises');
const {tmpdir} = require('node:os');
const path = require('node:path');
const {once} = require('node:events');
const {chromium} = require('playwright-core');

async function main() {
  const home = await mkdtemp(path.join(tmpdir(), 'igris-browser-'));
  const server = spawn(process.env.IGRIS_PYTHON || 'python',
    ['-B','-m','igris','--no-seed','--home',home,'--port','0'],
    {cwd:path.resolve(__dirname,'..'),stdio:['ignore','pipe','inherit']});
  let browser;
  try {
    const url = await new Promise((resolve,reject) => {
      const timer = setTimeout(()=>reject(Error('Studio startup timed out')),30000);
      server.once('error',reject);
      server.once('exit',code=>{clearTimeout(timer);reject(Error('Studio exited '+code))});
      server.stdout.on('data', chunk=>{
        const match=chunk.toString().match(/http:\/\/127\.0\.0\.1:\d+/);
        if(match){clearTimeout(timer);resolve(match[0])}
      });
    });
    browser=await chromium.launch({executablePath:process.env.IGRIS_CHROMIUM,headless:true,args:['--enable-unsafe-swiftshader']});
    const page=await browser.newPage({viewport:{width:1500,height:960}});
    page.setDefaultTimeout(7000);
    const errors=[];
    await page.route("**/*",route=>{const target=new URL(route.request().url());
      return /^https?:$/.test(target.protocol)&&target.origin!==url ? route.abort() : route.continue();
    });
    page.on('pageerror', e=>errors.push(e.message));
    const btn=name=>page.getByRole('button',{name,exact:true});
    const nav=name=>page.locator('.navitem[title="'+name+'"]').click();
    const dialog=page.locator('dialog[open]');
    const confirm=async(actor,evidence)=>{
      await dialog.getByLabel('Operator or reviewer identity').fill(actor);
      if(evidence)await dialog.getByLabel('Evidence, reason or conditions').fill(evidence);
      await dialog.getByRole('button',{name:'Confirm',exact:true}).click();
      await dialog.waitFor({state:'hidden'});
    };
    await page.goto(url);
    await page.getByRole('heading',{name:'Command center'}).waitFor();
    assert.equal(await page.locator('[data-node]').count(),79);
    await page.locator('[data-node="vr-business-analyst"]').press('Enter');
    await page.getByRole('button',{name:'Inspect versions'}).waitFor();
    await btn('New project').first().click();
    await dialog.getByLabel('Project name').fill('Browser validation cell');
    await btn('Continue').click();
    await dialog.getByLabel('Concept note or SOP').fill('Identify the inspection point.');
    for(let step=1;step<8;step++)await btn('Continue').click();
    await btn('Create project').click();
    await page.getByRole('heading',{name:'Browser validation cell'}).waitFor();
    await nav('Approvals');
    await btn('Review decision').click();
    await confirm('Fixture owner','Fixture scope reviewed');
    await nav('Execution Center');
    await page.locator('.central .rowbutton').first().click();
    await btn('Start').click();
    await confirm('Fixture author');
    await btn('Upload').click();
    await dialog.getByLabel('Original files').setInputFiles({name:'handoff.md',mimeType:'text/markdown',buffer:Buffer.from('# Inspection point')});
    await confirm('Fixture author');
    await btn('Submit').click();
    await confirm('Fixture author');
    await btn('Accept').click();
    await confirm('Fixture reviewer','Requirement checked against handoff');
    for(const name of ['Projects','Neural Brain','Production Pipeline','Skill Library','Execution Center','Knowledge Base','Asset Library','Quality Control','Tool Connections','Approvals','Analytics','Activity History','Settings']){
      await nav(name);
      await page.getByRole('heading',{level:1,name,exact:true}).waitFor();
    }
    await nav('Asset Library');
    await page.locator('.assetcard').filter({hasText:'handoff.md'}).click();
    await btn('Preview').click();
    await dialog.getByRole('heading',{name:'Inspection point',exact:true}).waitFor();
    await dialog.locator('footer button').click();
    await btn('Register file').click();
    const model={asset:{version:'2.0'},scenes:[{nodes:[0]}],nodes:[{mesh:0}],meshes:[{primitives:[{attributes:{POSITION:0}}]}],
      buffers:[{byteLength:36,uri:'data:application/octet-stream;base64,'+Buffer.from(new Float32Array([0,0,0,1,0,0,0,1,0]).buffer).toString('base64')}],
      bufferViews:[{buffer:0,byteLength:36}],accessors:[{bufferView:0,componentType:5126,count:3,type:'VEC3',min:[0,0,0],max:[1,1,0]}]};
    await dialog.getByLabel('Original files').setInputFiles({name:'triangle.gltf',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(model))});
    await dialog.getByRole('button',{name:'Confirm'}).click();
    await page.locator('.assetcard').filter({hasText:'triangle.gltf'}).click();
    await btn('Preview').click();
    await dialog.locator('canvas').waitFor();
    await dialog.locator('footer button').click();
    await page.reload();
    await page.getByRole('heading',{name:'Browser validation cell'}).waitFor();
    const snapshot=await page.evaluate(async()=>await(await fetch('/api/project?project='+localStorage.getItem('igris-project'))).json());
    assert.equal(snapshot.tasks[0].status,'Completed');
    assert.equal(snapshot.artifacts.length,3);
    assert.deepEqual(errors,[]);
    console.log('PASS: all 14 workspaces, 79 neural nodes, project wizard, approval, independent review, artifact previews, local 3D rendering and persistence');
  } finally {
    if(browser)await browser.close();
    if(server.exitCode===null && server.signalCode===null){const ended=once(server,'exit');server.kill();await ended}
    if(path.dirname(home)===path.resolve(tmpdir())&&path.basename(home).startsWith('igris-browser-'))await rm(home,{recursive:true,force:true});
  }
}
main().catch(e=>{console.error(e);process.exitCode=1});
