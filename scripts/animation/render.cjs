const { createCanvas, loadImage, Path2D } = require("@napi-rs/canvas");
const { GIFEncoder, quantize } = require("gifenc");
const { bedroom } = require("./cels.cjs");
const fs = require("node:fs"),
  path = require("node:path");
const draw = [bedroom, require("./studio.cjs")];
const root = path.join(__dirname, "../.."),
  hero = path.join(root, "assets/hero");
const roles = ["C++ 开发", "Agent 开发"],
  names = ["cover", "agent"];
const frames = 72,
  delay = 70,
  W = 980,
  H = 375;
const canvas = createCanvas(W, H),
  g = canvas.getContext("2d");
const clip = new Path2D("M635 2H1398V534H556Z");
const plates = [],
  images = [];
function drawScene(i, t) {
  g.save();
  g.clip(clip);
  if (i) {
    g.translate(554, 0);
    g.scale(846 / 1536, 846 / 1536);
  }
  draw[i](g, images[i], plates[i], t);
  g.restore();
}
function paint(i, f, dark) {
  const t = (f * delay) / 1000;
  g.save();
  g.scale(W / 1400, H / 536);
  g.imageSmoothingQuality = "high";
  g.drawImage(images[dark ? names.length : 0], 0, 0);
  drawScene(i, t);
  // A short diagonal wipe, with the label stationary and on its own track.
  if (f >= frames - 6) {
    const x = 1420 - (f - frames + 7) * 127;
    g.save();
    g.clip(new Path2D("M" + x + " 0H1400V536H" + (x - 80) + "Z"));
    drawScene((i + 1) % names.length, 0);
    g.restore();
  }
  const label = roles[i].slice(0, Math.min(roles[i].length, 1 + Math.floor(f / 2.4)));
  g.fillStyle = dark ? "#cbbaff" : "#514496";
  g.font = 'bold 55px "Consolas","Microsoft YaHei"';
  g.fillText(label, 60, 421);
  if (f < 20 || f % 14 < 8) g.fillRect(67 + g.measureText(label).width, 417, 25, 5);
  for (let j = 0; j < names.length; j++) {
    g.fillStyle = dark ? "#b5a3f5" : "#7865cb";
    g.globalAlpha = j === i ? 1 : 0.29;
    g.beginPath();
    g.roundRect(60 + j * 54, 470, 42, 7, 3);
    g.fill();
  }
  g.restore();
  return g.getImageData(0, 0, W, H).data;
}
function table(rgba) {
  const pal = quantize(rgba, 253, { format: "rgb565" });
  pal.push([255, 248, 227], [255, 225, 151]);
  const cache = new Uint8Array(1 << 21);
  function map(p) {
    const result = new Uint8Array(W * H);
    for (let k = 0, n = 0; k < p.length; k += 4, n++) {
      const r = p[k],
        green = p[k + 1],
        b = p[k + 2],
        key = ((r >> 1) << 14) | ((green >> 1) << 7) | (b >> 1);
      if (!cache[key]) {
        let score = Infinity,
          best = 0;
        for (let j = 0; j < pal.length; j++) {
          const col = pal[j],
            d = (col[0] - r) ** 2 + 1.35 * (col[1] - green) ** 2 + (col[2] - b) ** 2;
          if (d < score) {
            score = d;
            best = j;
          }
        }
        cache[key] = best + 1;
      }
      result[n] = cache[key] - 1;
    }
    return result;
  }
  return { map, palette: pal.concat([[0, 0, 0]]) };
}
async function run() {
  for (const name of [...names, "night"]) images.push(await loadImage(path.join(hero, name + ".webp")));
  for (const name of names)
    plates.push(await loadImage(path.join(root, "design", name + "-plate.webp")));
  const preview = process.argv[2];
  if (preview) {
    const sheet = createCanvas(2 * 590, names.length * H),
      s = sheet.getContext("2d");
    for (let i = 0; i < names.length; i++)
      for (let j = 0; j < 2; j++) {
        paint(i, j ? 36 : 3, false);
        s.drawImage(canvas, W - 590, 0, 590, H, j * 590, i * H, 590, H);
      }
    fs.writeFileSync(preview, sheet.toBuffer("image/png"));
    return;
  }
  for (const dark of [false, true]) {
    const enc = GIFEncoder();
    let previous;
    for (let i = 0; i < names.length; i++) {
      const { map, palette } = table(paint(i, 28, dark));
      for (let f = 0; f < frames; f++) {
        const pixels = map(paint(i, f, dark));
        const delta = pixels.slice();
        if (f > 0) for (let j = 0; j < pixels.length; j++) if (pixels[j] === previous[j]) delta[j] = 255;
        enc.writeFrame(delta, W, H, {
          palette,
          repeat: 0,
          delay,
          transparent: f > 0,
          transparentIndex: 255,
          dispose: 1,
        });
        previous = pixels;
      }
    }
    enc.finish();
    const dest = path.join(hero, dark ? "roles-night.gif" : "roles.gif");
    fs.writeFileSync(dest, enc.bytes());
    console.log(dest, fs.statSync(dest).size);
  }
}
run().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
