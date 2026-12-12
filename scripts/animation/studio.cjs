const { ctxTools, beat } = require("./cels.cjs");
const { sin, cos, PI } = Math;
function studio(g, art, plate, t) {
  const { joint, fill, cut, stroke, dot, glow } = ctxTools(g, art);
  const check = beat(t, 1.6, 2.28, 3, 3.65);
  const breath = sin(t * 1.62);
  g.drawImage(plate, 0, 0);
  // Activity flows along actual links in the diagram.
  const nodes = [
    [928, 102],
    [884, 153],
    [906, 226],
    [1011, 283],
    [1087, 267],
    [1155, 229],
    [1098, 166],
  ];
  for (const [i, [x, y]] of nodes.entries()) {
    const q = (t * 0.84 + i * 0.37) % 1,
      xx = 998 + (x - 998) * q,
      yy = 193 + (y - 193) * q;
    if (q > 0.15 && q < 0.87) {
      glow(xx, yy, 14, "#fff9da", 1);
      dot(xx, yy, 4.6, "#fff8da");
    }
    if (q > 0.8) {
      glow(x, y, 41, "#ffead2", (q - 0.8) * 2.8);
    }
  }
  if (check > 0.01) {
    glow(999, 190, 90, "#fff0be", check * 0.61);
  }
  // Wisps travel away from the coffee. Draw a new pair of curves for each frame.
  for (let j = 0; j < 2; j++) {
    let q = (t * 0.54 + j * 0.48) % 1,
      x = 1125 + j * 25,
      y = 482 - q * 92;
    let a = sin(PI * q) * 0.63;
    stroke(
      "M" + x + " " + y + "c" + 12 * sin(t * 3 + j) + " -18 -23 -33 " + 8 * cos(t * 4) + " -52",
      "rgba(255,249,243," + a + ")",
      3,
    );
  }
  // Set the legs and chair back independently from the upper body.
  cut("M54 765L481 588L625 608L767 717L758 743L851 768L981 896L983 1024H116Z");
  joint(453, 911, breath * 0.53, 0, -4 * breath, () => {
    cut(
      "M146 759L147 663L176 627L210 616L258 642L290 620L373 565L516 542L581 516L611 525L627 562L625 601L595 617L578 653L523 695L481 715L557 748L631 778L664 815L714 802L768 756L871 740L867 847L812 974L776 1024H256Z",
    );
  });
  // Independent left and right keystroke patterns with short reading pauses.
  const press = (phase, rate = 17) => (1 - check) * Math.pow(Math.max(0, sin(t * rate + phase)), 2);
  const L = press(0),
    R = press(3.9, 15);
  const left =
    "M591 521L649 493L691 444L705 429L722 430L733 424L748 430L756 429L778 440L786 451L762 446L734 458L721 504L748 496L771 485Q787 487 776 498L762 511L724 531L673 536L626 566Z";
  const right =
    "M817 668L828 621L816 580L826 543L844 523L851 524L849 538L837 562L856 542L872 510L882 500Q893 498 888 512L875 541L893 516L905 505L913 510L910 522L891 552L912 524L921 521L926 537L906 568L927 546L932 542L934 561L911 584L889 621L879 628L871 670Z";
  for (const d of [left, right]) joint(0, 0, 0, 8, 12, () => fill(d, "#3932494b"));
  joint(603, 541, -2.1 * L - 2.9 * check, 3 * L, -2 * L, () => {
    cut(left);
    joint(725, 469, 7 * press(1.7), 0, 0, () =>
      cut("M714 468L764 448L782 452L798 466Q797 477 784 470L767 465L738 478L715 512Z"),
    );
    joint(729, 453, -5 * press(4.5), 0, 0, () =>
      cut("M708 460L748 430L758 429L781 442L785 451L758 444L722 469Z"),
    );
  });
  joint(845, 653, 3.2 * R + 3 * check, 2 * R, -2 * check, () => {
    cut(right);
    // Highlight the knuckles on the rebound.
    stroke("M841 577Q856 " + (559 - 4 * R) + " 870 535", "#ffecd45c", 3);
  });
  cut(
    "M698 814L722 802L768 712L795 684L803 656Q848 640 879 665L888 702L882 724L895 759L854 880L820 968L784 1024H521L536 904Z",
  );
  // Neck and head turn to the right screen while typing pauses.
  fill("M272 688L293 643L445 530L479 588L447 645L423 642L425 698L464 724Q351 796 269 704Z", "#d3b0a3");
  cut("M276 690L293 643L445 530L479 588L447 645L425 642L425 698L461 724Q360 783 275 704Z");
  joint(
    362,
    672,
    3.9 * check - 0.7 * breath + 0.48 * sin(t * 3.9),
    1.5 * breath,
    -5 * breath - 6 * check,
    () => {
      cut(
        "M162 570Q148 544 170 503Q145 496 127 469Q159 488 212 453L233 416L196 451L213 401Q162 420 147 458Q154 411 232 391Q195 381 185 349Q194 365 225 355L227 340Q244 312 325 321L374 323Q342 282 301 296Q353 260 414 303L434 339Q446 312 419 291Q467 309 458 349Q498 335 524 394Q506 368 477 371Q523 385 536 430L568 446Q558 456 534 449Q554 479 538 521Q537 489 524 473L533 522L554 541L518 530Q516 577 495 591L500 557Q480 594 491 605L480 596L435 622L417 672L400 650L389 689L376 669L346 702L345 674L312 707L310 677L289 697L284 659L249 672L259 643L241 613Q244 636 221 638L230 619L210 581L214 617L199 581Q186 599 167 601Q196 591 187 527Z",
      );
    },
  );
  cut("M26 738Q42 676 100 700L470 871Q555 916 573 1024H124Z");
}
module.exports = studio;
