const { ctxTools, blink, eyelid, smooth, beat } = require("./cels.cjs");
const { sin, cos } = Math;
function fantasy(g, art, plate, t) {
  const { joint, layer, cut, fill, stroke, glow, star, dot } = ctxTools(g, art);
  g.drawImage(plate, 0, 0);
  const breathe = sin(t * 1.63 - 0.7),
    invite = beat(t, 0.35, 1.64, 2.65, 4.52);
  // Wind travels from the clasp toward the free tip of the scarf.
  const gust = sin(2.65 * t),
    h = sin(2.65 * t - 0.75),
    k = sin(2.65 * t - 1.5);
  const a = 58 + 31 * k,
    b = 88 + 20 * h,
    c = 177 + 19 * gust;
  // A back fold is drawn from the fixed clasp toward the leading edge.
  fill(
    "M0 " +
      a +
      " L144 " +
      (a - 24) +
      "L344 " +
      (b + 32) +
      "L375 " +
      (c + 40) +
      "L486 " +
      (c + 49) +
      "L670 418L368 336L305 " +
      (c + 55) +
      " L140 " +
      (b + 79) +
      "L0 " +
      (a + 230) +
      "Z",
    "#a59aab",
  );
  fill(
    "M0 " + a + " L144 " + (a - 24) + "L317 " + (c + 42) + "L151 " + (b + 50) + "L0 " + (a + 36) + "Z",
    "#a997a5",
  );
  fill("M0 " + (a + 36) + "L127 " + (b + 28) + "L0 " + (a + 137) + "Z", "#dac5c5");
  fill("M144 " + (a - 24) + "L344 " + (b + 32) + "L315 " + (c - 16) + "Z", "#ffebdb");
  fill(
    "M144 " + (a - 24) + "L315 " + (c - 16) + "L375 " + (c + 40) + "L302 " + (c + 12) + "Z",
    "#e4cfc9",
  );
  fill(
    "M344 " + (b + 32) + "L375 " + (c + 40) + "L366 " + (c + 52) + "L315 " + (c - 16) + "Z",
    "#c4acb1",
  );
  fill("M303 " + (c + 12) + "L486 " + (c + 49) + "L630 376L356 291Z", "#c5adb0");
  fill("M316 " + (c + 55) + "L533 " + (c + 123) + "L675 437L502 382L361 294Z", "#e4cdca");
  fill("M368 " + (c + 36) + "L486 " + (c + 49) + "L548 305Z", "#a291a1");
  // The reverse of the folds catches a warm rim of sunlight.
  stroke("M0 " + a + "L144 " + (a - 24) + "L344 " + (b + 32), "#fff1df", 2.5);
  fill("M144 " + (a - 24) + "L241 " + (b - 3) + "L279 " + (b + 48) + "Z", "#f6e1d7");
  fill("M0 " + (a + 36) + "L143 " + (b + 28) + "L101 " + (b + 57) + "L0 " + (a + 85) + "Z", "#bdabaf");
  fill("M306 " + (c + 21) + "L518 " + (c + 114) + "L621 373L489 318Z", "#d9c3be");
  // Character silhouette, including neck behind the raised collar.
  const tilt = -2.65 * invite + 0.57 * breathe;
  joint(813, 404, tilt, 2 * invite, 5 - 3 * breathe + 3 * invite, () => {
    cut(
      "M741 423Q736 407 729 395L725 411L709 380L698 388L697 373L678 363L663 344L648 329L640 308L610 298L629 273L618 259L614 216L639 177L659 121L721 88L765 55L814 49L870 68L908 88L948 120L941 144L985 174L991 218L1014 249L987 231Q1009 254 1001 283Q994 254 968 244Q979 296 991 308L972 296L955 340L957 323Q936 365 957 378L929 361L924 389L910 380L913 406L893 397L888 425L882 449L876 466L855 435Z",
    );
    // The long locks pivot independently with a lag from the head movement.
    joint(781, 107, 2.4 * sin(2.65 * t - 0.6), 0, 0, () => {
      cut(
        "M728 109Q744 46 766 28Q794 4 811 34Q793 11 760 43L746 69Q820 20 869 54Q844 42 821 51L893 74L908 110L806 142Z",
      );
      cut("M743 91Q702 15 674 58Q684 20 721 41Q742 55 743 91Z");
    });
    joint(865, 110, 3.9 * sin(t * 2.65 - 0.85), 0, 0, () => {
      cut(
        "M812 118Q833 82 874 63Q916 39 900 3Q923 16 916 61Q938 37 932 20Q942 41 909 85Q971 90 971 60Q977 90 949 92L978 106Q948 96 925 112L876 142Z",
      );
    });
    joint(889, 158, 4.1 * sin(t * 2.65 - 0.26), 0, 0, () => {
      cut(
        "M852 126Q985 153 1006 59L999 24Q1051 109 963 166Q1018 176 1033 140Q1029 187 967 198L920 191Z",
      );
      cut("M920 169L968 185Q997 235 1026 216Q1017 236 976 228L954 221Z");
    });
    joint(690, 171, -2.9 * sin(2.65 * t + 0.12), 0, 0, () => {
      cut(
        "M719 120L743 73Q634 43 613 125Q641 83 695 91Q636 107 628 144L649 127Q587 156 591 193Q593 171 636 158L608 204Q577 215 572 197Q584 235 618 215L604 250Q621 227 627 226Q611 268 585 253Q600 275 627 269Q626 305 599 296Q620 314 641 297L626 319L658 308L707 203Z",
      );
    });
    const z = blink(t, [0.94, 3.53]);
    eyelid(g, 694, 270, 66, 28, -7, z, "#d8b6b2");
    eyelid(g, 828, 253, 69, 28, -6, z, "#dab7b4");
    if (z < 0.25) {
      dot(742, 264, 2 + invite, "#fffcf3");
      dot(866, 248, 2 + invite, "#fffcf3");
    }
    // In-between drawings of the smile.
    if (invite > 0.01) {
      fill("M762 345Q814 334 850 336L848 349L765 355Z", "#d4b4b2");
      stroke(
        "M766 350 Q783 " +
          (345 + 11 * invite) +
          " 808 " +
          (345 + 7 * invite) +
          " T846 " +
          (341 - 5 * invite),
        "#594556",
        2.9,
      );
    }
  });
  cut(
    "M527 312L746 426L846 490L940 514L1025 444L1081 490L1073 545L1127 572L1144 631L1185 662L1145 670L1081 637L954 635L766 547L720 555L668 514L654 474L603 416Z",
  );
  // Separate sleeve and reaching palm, hinged at the elbow and wrist.
  joint(571, 527, 3.2 * invite, 5 * invite, -5 * invite, () => {
    cut("M416 451L442 417L506 396Q663 453 637 637L598 737L572 758L534 691L515 589L485 522Z");
    joint(525, 665, 4.8 * invite, 4 * invite, 1.5 * breathe, () => {
      cut(
        "M354 568L367 511L333 471Q277 394 296 375Q317 340 390 404L412 451Q439 492 483 517L504 544L525 643Q588 667 578 747Q634 776 652 778Q718 803 711 833Q707 853 681 843L563 819L476 782Q530 905 482 931Q451 933 442 897L402 803L402 718Q371 740 335 774Q274 881 237 851Q210 830 267 746L324 672L314 644L209 648L130 659Q90 661 94 629Q115 581 220 577L291 570L334 574Z",
      );
    });
  });
  // Windblown sparks converge above the open palm.
  const strength = beat(t, 0.15, 1.75, 2.42, 4.68);
  const sx = 408 + 32 * sin(t * 2.4),
    sy = 489 - 172 * strength + 8 * sin(t * 3);
  glow(sx, sy, 124, "#ffdd85", strength * 0.65);
  for (let j = 0; j < 22; j++) {
    const phase = t * 1.65 + j * 2.39996,
      rr = 31 + ((j * 27) % 143);
    const x = sx + cos(phase) * rr,
      y = sy + sin(phase) * rr * 0.43 - (x - sx) * 0.35;
    star(x, y, 3 + (j % 6), strength * (0.56 + 0.42 * sin(j + t * 6)));
  }
  layer(() => {
    g.translate(sx, sy);
    g.rotate(t * 0.89);
    g.globalAlpha = strength;
    const r = 26 * strength + 4;
    stroke("M0 -" + r + "L" + r + " 0L0 " + r + "L-" + r + " 0Z", "#fff3c6", 2.2);
    star(0, 0, 22 * strength);
  });
  for (const [i, [x, y]] of [
    [1177, 115],
    [1426, 72],
    [1107, 244],
    [1310, 331],
    [1174, 363],
    [1278, 45],
  ].entries()) {
    const s = (sin(3.4 * t + i * 4.31) + 1) / 2;
    glow(x, y, 40, "#ffdd9f", 0.53 * s);
    star(x, y, 5 + s * 17, 0.94);
  }
  const q = t * 1.38;
  const x = 1280 + 182 * cos(q),
    y = 207 + 97 * sin(q) - 0.51 * (x - 1280);
  glow(x, y, 28, "#ffe299", 0.9);
  star(x, y, 12);
}
module.exports = fantasy;
