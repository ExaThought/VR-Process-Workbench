import {Box3, Color, DirectionalLight, HemisphereLight, LoadingManager, PerspectiveCamera, Scene, Vector3, WebGLRenderer} from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';

// Keep native file access in the server. The loader receives one self-contained artifact.
export async function mountModel(host, file, signal) {
  const response = await fetch(file, {signal});
  if (!response.ok) throw Error('Model file unavailable');
  const manager = new LoadingManager();
  manager.setURLModifier(uri => {
    if (uri.startsWith('data:') || uri.startsWith('blob:')) return uri;
    throw Error('Export a self-contained GLB or embed the glTF companion files.');
  });
  const model = await new GLTFLoader(manager).parseAsync(await response.arrayBuffer(), '');
  if (signal.aborted) return;
  const renderer = new WebGLRenderer({antialias:true});
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new Scene();
  scene.background = new Color(0x101921);
  scene.add(model.scene, new HemisphereLight(0xffffff,0x63777d,2));
  const light = new DirectionalLight(0xffffff,2);
  light.position.set(2,4,3); scene.add(light);
  const box = new Box3().setFromObject(model.scene);
  const center = box.getCenter(new Vector3());
  const span = Math.max(.01,box.getSize(new Vector3()).length());
  const camera = new PerspectiveCamera(42,1,span/1000,span*100);
  camera.position.copy(center).add(new Vector3(.85,.55,1.05).multiplyScalar(span));
  const controls = new OrbitControls(camera,renderer.domElement);
  controls.target.copy(center); controls.update();
  const draw = () => renderer.render(scene,camera);
  controls.addEventListener('change',draw);
  host.appendChild(renderer.domElement);
  function resize(){
    const width = host.clientWidth || 400;
    renderer.setSize(width,320);
    camera.aspect=width/320; camera.updateProjectionMatrix(); draw();
  }
  const observer=new ResizeObserver(resize);
  observer.observe(host); resize();
  signal.addEventListener('abort',()=>{
    observer.disconnect(); controls.dispose(); renderer.dispose(); renderer.domElement.remove();
    model.scene.traverse(obj=>{
      obj.geometry?.dispose();
      for (const material of [].concat(obj.material||[])) {
        for (const v of Object.values(material)) if(v?.isTexture)v.dispose();
        material.dispose();
      }
    });
  },{once:true});
}
