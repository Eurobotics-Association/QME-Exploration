// QME-Lab 0.1.0. All physics is in the downloadable qme.py file.
const base = 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/';
let runtime;
async function prepare() {
  postMessage({status:'Loading Python from jsDelivr…'});
  importScripts(base + 'pyodide.js');
  const py = await loadPyodide({indexURL:base});
  postMessage({status:'Loading NumPy and SciPy…'});
  await py.loadPackage(['numpy','scipy']);
  const response = await fetch('qme.py?v=0.1.0');
  if (!response.ok) throw Error('Could not read the Python engine.');
  py.FS.writeFile('qme.py', await response.text());
  py.globals.set('report', percent => postMessage({status:'Computing · '+percent+'%'}));
  py.runPython('import qme, json');
  return py;
}
onmessage = async ({data}) => {
  try {
    runtime ??= prepare();
    const py = await runtime;
    postMessage({status:'Solving equations…'});
    py.globals.set('case_json', JSON.stringify(data));
    const result = py.runPython('json.dumps(qme.simulate(json.loads(case_json), report), allow_nan=False)');
    postMessage({result:JSON.parse(result)});
  } catch (e) {
    postMessage({error:String(e.message || e).trim().split('\n').pop()});
  }
};
