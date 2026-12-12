/* Coordinates follow the full-resolution artwork. Articulated cels are rigid;
   their per-frame silhouette changes are drawn separately. */
const { Path2D } = require("@napi-rs/canvas");
const PI = Math.PI,
  sin = Math.sin,
  cos = Math.cos;
function smooth(t) {
  t = Math.max(0, Math.min(1, t));
  return t * t * (3 - 2 * t);
}
function beat(t, a, b, c, d) {
  return smooth((t - a) / (b - a)) - smooth((t - c) / (d - c));
}
function ctxTools(g, art) {
  const path = (d) => new Path2D(d);
  function layer(fn) {
    g.save();
    fn();
    g.restore();
  }
  function joint(x, y, angle, dx, dy, fn) {
    layer(() => {
      g.translate(x + dx, y + dy);
      g.rotate((angle * PI) / 180);
      g.translate(-x, -y);
      fn();
    });
  }
  function fill(d, color) {
    g.fillStyle = color;
    g.fill(path(d));
  }
  function cut(d, img = art) {
    layer(() => {
      g.clip(path(d));
      g.drawImage(img, 0, 0);
    });
  }
  function stroke(d, color, width) {
    g.strokeStyle = color;
    g.lineWidth = width;
    g.lineCap = "round";
    g.stroke(path(d));
  }
  function dot(x, y, r, color) {
    g.beginPath();
    g.arc(x, y, r, 0, 2 * PI);
    g.fillStyle = color;
    g.fill();
  }
  function glow(x, y, r, color, alpha) {
    layer(() => {
      g.globalAlpha = Math.min(1, Math.max(0, alpha));
      const q = g.createRadialGradient(x, y, 0, x, y, r);
      q.addColorStop(0, color);
      q.addColorStop(1, color.slice(0, 7) + "00");
      dot(x, y, r, q);
    });
  }
  function star(x, y, r, alpha = 1) {
    layer(() => {
      g.translate(x, y);
      g.globalAlpha = alpha;
      g.scale(r, r);
      fill("M0 -1 Q.1 -.12 .72 0 Q.1 .12 0 1 Q-.1 .12 -.72 0 Q-.1 -.12 0 -1", "#fffbe7");
    });
  }
  return { layer, joint, fill, cut, stroke, dot, glow, star };
}

// A blink uses an accelerating upper lid and slower opening, with the lower lid anchored.
function eyelid(g, x, y, w, h, angle, z, tone) {
  if (z <= 0) return;
  const { joint, fill, stroke } = ctxTools(g);
  joint(x, y, angle, 0, 0, () => {
    g.translate(x, y);
    g.scale(w / 70, h / 28);
    const cy = -22 + z * 42;
    fill("M-2 3 Q31 -25 72 1 L70 6 Q35 " + cy + " 0 5Z", tone);
    if (z > 0.86) fill("M-2 2 Q34 -26 70 1 L58 15 Q28 21 10 15Z", tone);
    fill("M-2 0 Q32 " + (cy - 4) + " 72 0 Q36 " + (cy + 6) + " 4 6Z", "#433c53");
    stroke("M2 2 Q29 " + (cy + 1) + " 69 1", "#383548", 2.1);
  });
}
function blink(t, starts) {
  return Math.max(0, ...starts.map((a) => beat(t, a, a + 0.085, a + 0.16, a + 0.31)));
}
function bedroom(g, art, plate, t) {
  const { joint, cut, glow, star, fill, layer } = ctxTools(g, art);
  const breath = sin(t * 1.68 - 0.7),
    glance = beat(t, 1.52, 2.25, 2.94, 3.7);
  const typing = 1 - beat(t, 1.35, 1.6, 3, 3.3);
  g.drawImage(plate, 0, 0);
  // Preserve the original window, bedding and tray. Leave clean keys under the fingers.
  cut(
    "M570 0H937V246L875 347L789 343L780 390L810 421L961 425L1007 443L1010 508L1081 517L1211 496L1322 446L1400 424V536H540Z",
  );
  // Far sleeve and upper body rise together, anchored behind the foreground elbow.
  joint(1187, 469, -0.38 * breath, 0, -2.5 * breath, () => {
    cut(
      "M888 375L913 362L927 354L938 356L946 342L960 336L988 306L1014 277L1039 259L1070 252L1103 249L1129 252L1171 247L1216 239L1259 254Q1290 262 1289 304L1286 349L1269 390L1228 463L1200 494L1111 492L1060 500L1019 483L1012 452L1032 418L975 401Z",
    );
    fill("M1119 218L1167 183L1174 207L1135 250Z", "#927982");
    cut("M1100 261L1132 251L1137 225L1177 174L1205 245Q1153 282 1105 281Z");
    // Turn slightly toward the screen, then return to the keyboard.
    joint(
      1156,
      224,
      3.3 * glance - 0.65 * breath + typing * 0.48 * sin(4 * t),
      -1.8 * glance,
      -1.8 * glance,
      () => {
        cut(
          "M1124 235L1110 240L1078 207L1064 195L1050 207L1059 194L1041 179L1042 195L1029 166L1013 181Q1025 167 1017 137L1003 160L1006 133L981 131Q1011 129 1027 93L1004 111L1019 90L1003 66Q1010 80 1031 76Q1018 64 1035 40Q1056 8 1089 19Q1059 16 1049 59Q1089 3 1157 24Q1137 17 1122 33Q1169 33 1191 15Q1186 30 1166 41L1196 54Q1217 53 1232 39Q1224 56 1206 66Q1234 65 1251 96Q1240 88 1212 85Q1237 95 1248 122L1215 115Q1234 133 1254 128L1223 141L1196 141L1225 149L1209 153Q1206 167 1219 180L1198 173Q1196 193 1205 204L1191 199L1194 218L1181 193L1171 184L1151 214Z",
        );
        const z = blink(t, [1.34, 3.61]);
        eyelid(g, 1103, 167, 34, 15, -10, z, "#debfba");
        eyelid(g, 1058, 172, 18, 12, 19, z, "#cfada8");
      },
    );
  });
  // Wrist hinges and independent finger cels. Keys stay fixed.
  const tap = (phase) => typing * Math.pow(Math.max(0, sin(t * 15 + phase)), 2);
  joint(899, 373, 1.7 * tap(0), 0, 0, () => {
    cut(
      "M791 380L797 362L827 349L833 352L846 350L880 366L902 366L928 385L879 393L844 370L823 374L812 381Z",
    );
    joint(810, 366, -10 * tap(0.3), 0, 0, () =>
      cut("M816 357L798 361L784 377L783 390L790 388L798 375L815 369Z"),
    );
    joint(823, 364, 8 * tap(1.6), 0, 0, () =>
      cut("M830 353L807 361L795 377L789 398L797 399L808 376L827 365Z"),
    );
    joint(838, 365, 10 * tap(3.5), 0, 0, () =>
      cut("M849 351L819 363L809 377L802 401L809 399L825 373L848 366Z"),
    );
  });
  joint(1029, 434, 1.1 * tap(3.5), 0, 0, () => {
    cut(
      "M839 392L851 373L891 365L943 390L1033 418L1038 427L1034 461L1013 453L1012 444L952 423L918 418L884 399L860 401Z",
    );
    joint(859, 380, 9 * tap(3), 0, 0, () =>
      cut("M874 371L850 375L838 389L826 407L833 408L851 388L870 382Z"),
    );
    joint(872, 387, 10 * tap(4.8), 0, 0, () =>
      cut("M882 376L856 380L841 395L835 411L841 412L858 394L877 389Z"),
    );
    joint(884, 393, 8 * tap(6), 0, 0, () =>
      cut("M892 388L871 390L855 401L848 413L853 415L874 401L891 402Z"),
    );
  });
  // Soft laptop light and a short meteor through the open window.
  glow(1047, 210, 115, "#c7e7ff", 0.09 + 0.08 * glance);
  layer(() => {
    g.clip(new Path2D("M638 0H786L763 166H610Z"));
    const q = smooth((t - 1.37) / 0.97);
    if (q > 0 && q < 1) {
      const x = 805 - q * 230,
        y = 16 + q * 120;
      fill("M" + x + " " + y + "l75 -41 -72 42Z", "#fff8dfba");
      star(x, y, 6);
    }
    for (let i = 0; i < 5; i++)
      star(665 + i * 21, 36 + ((i * 39) % 114), 2 + (i % 3), 0.5 + 0.44 * sin(t * 3 + i));
  });
}
module.exports = { ctxTools, blink, eyelid, smooth, beat, bedroom };
