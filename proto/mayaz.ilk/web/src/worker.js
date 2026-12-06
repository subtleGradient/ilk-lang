// The module worker behind loadInWorker: one Model per worker, calls answered in order.
import { load } from "./mayaz.js";

let model = null, actual = null;
self.onmessage = async ({ data: { id, method, args } }) => {
  try {
    let result;
    if (method === "load") {
      const { progress, ...opts } = args[0];
      model = await load({ ...opts, onProgress: progress ? (p) => self.postMessage({ progress: p }) : null });
      actual = model.info.engine.actual;
      result = model.info;
    } else if (method === "close") {
      model?.close();
      model = null;
    } else if (method === "lastRun") {
      result = model?.lastRun ?? null;
    } else {
      if (!model) throw Object.assign(new Error("this model is closed"), { code: "closed" });
      result = await model[method](...args);
      if (result instanceof Float32Array) result = Array.from(result);
    }
    // the engine changed under the model (a lost GPU, recovered on Wasm): the page's info follows
    const info = model && model.info.engine.actual !== actual ? model.info : undefined;
    if (info) actual = info.engine.actual;
    self.postMessage({ id, result, info });
  } catch (e) {
    self.postMessage({ id, error: { code: e.code, message: e.message, detail: JSON.parse(JSON.stringify(e.detail ?? null)) } });
  }
};
