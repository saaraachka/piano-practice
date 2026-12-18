# Packs Basic Pitch's model folder into one JS file (mic-test/model.js),
# so the page loads it with tf.io.fromMemory instead of fetching a .bin file.
# Usage: python3 pack-model.py node_modules/@spotify/basic-pitch/model ../mic-test/model.js
import base64, json, sys
src, out = sys.argv[1], sys.argv[2]
m = json.load(open(f"{src}/model.json"))
w = open(f"{src}/{m['weightsManifest'][0]['paths'][0]}", "rb").read()
art = {k: m[k] for k in m if k != "weightsManifest"}
art["weightSpecs"] = m["weightsManifest"][0]["weights"]
open(out, "w").write("window.BP_MODEL=" + json.dumps(art, separators=(",", ":")) +
                     ';window.BP_WEIGHTS="' + base64.b64encode(w).decode() + '";')
