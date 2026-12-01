// Learn, the numbers: one step of the lab (z -> z^n + c) broken into simple moves, with the words for each. No DOM.
// The chain of moves ends exactly where MATH[id] (10-approaches.js) ends: every clamp and special case of that
// file is repeated here (the Mercator clamps, the fallback side of a point on an axis, the length cap aprPow).
const learnRz = (v, a) => { const c = Math.cos(a), s = Math.sin(a); return [c * v[0] - s * v[1], s * v[0] + c * v[1], v[2]]; };
const learnRx = (v, a) => { const c = Math.cos(a), s = Math.sin(a); return [v[0], c * v[1] - s * v[2], s * v[1] + c * v[2]]; };
const learnWrap = a => { const w = a - 2 * PI * Math.round(a / (2 * PI)); return w <= -PI ? w + 2 * PI : w; };   // into (-180°, 180°]

// Words. Angles in whole degrees, lengths to two decimals, a real minus sign.
function learnDeg(rad) { const d = Math.round(rad * 180 / PI); return (d < 0 ? '−' : '') + Math.abs(d) + '°'; }
function learnNum(x, coord) {
  if (!isFinite(x)) return 'more than the lab can count';
  const a = Math.abs(x);
  if (a >= 1e6 || (!coord && a > 1e-12 && a < 0.005)) {
    let e = Math.floor(Math.log10(a)), m = a / 10 ** e;
    if (+m.toFixed(1) >= 10) { m /= 10; e++; }
    return (x < 0 ? '−' : '') + m.toFixed(1) + ' × 10' + aprSup(e);
  }
  const s = a.toFixed(2);
  return (x < 0 && +s !== 0 ? '−' : '') + s;
}
const learnPt = (v, space) => (space === 1 ? learnNum(v[0], true) : '(' + (space === 2 ? [v[0], v[1]] : v).map(x => learnNum(x, true)).join(', ') + ')');
const learnMul = n => (aprIs(n, 2) ? 'Squaring doubles it to ' : aprIs(n, 3) ? 'Cubing triples it to ' : `The power ${aprNum(n)} multiplies it by ${aprNum(n)}, to `);
const learnPowWord = n => (aprIs(n, 2) ? 'squared' : aprIs(n, 3) ? 'cubed' : 'raised to the power ' + aprNum(n));
const learnSame = rad => (Math.abs(rad) > PI + 1e-9 ? ` (the same direction as ${learnDeg(learnWrap(rad))})` : '');
// Words for what a move does to every dot at once (a move's `all`).
const learnTimes = n => (aprIs(n, 2) ? 'doubled' : aprIs(n, 3) ? 'tripled' : `multiplied by ${aprNum(n)}`);
const learnAllTurn = (n, what) => (aprIs(n, 1) ? 'the power is 1, so no dot turns' : `every dot’s ${what} is ${learnTimes(n)}`);
// what: "distance from the centre"; a: where a far dot moves ("out"), b: where a near dot moves ("in")
function learnAllStretch(n, what, a = 'out', b = 'in') {
  if (aprIs(n, 1)) return 'the power is 1, so no dot moves';
  const how = `every dot’s ${what} is ${learnPowWord(n)}`;
  if (n > 1) return `${how}, so dots further out than 1 move ${a} and dots nearer than 1 move ${b}`;
  if (n > 0) return `${how}, so every dot moves towards the distance 1`;
  if (n < 0) return `${how}: with a negative power near dots go far ${a} and far dots come ${b}`;
  return `${how}, so every dot goes to the distance 1`;
}
const LEARN_NO_DIR = 'The point is at the origin. It has no direction, so there is nothing to turn.';

// Small geometry
// the direction d carried the short way round the sphere toward the direction e, by the fraction t
function learnSlerp(d, e, t) {
  const c = clamp(dot(d, e), -1, 1);
  let w = sub(e, scl(d, c)), lw = len(w), ang = Math.atan2(lw, c);
  if (lw < 1e-12) {
    if (c > 0) return d;
    w = cross(d, Math.abs(d[2]) < 0.9 ? [0, 0, 1] : [1, 0, 0]); lw = len(w); ang = PI;   // exactly opposite: no short way, one is picked
  }
  const om = ang * t;
  return add(scl(d, Math.cos(om)), scl(w, Math.sin(om) / lw));
}
// The length goes from |v| to R the way r^(1 + t(n - 1)) does (evenly on a log scale); the direction is kept. When
// the length changes by more than about e^20, most of the distance is covered in the last few hundredths of the move.
// A point at the origin has no direction: `rule(v)` is where the rule itself sends it.
function learnScale(v, R, t, rule) {
  const r = len(v);
  if (!(r > 0)) {
    const T = rule(v), L = T ? len(T) : 0;
    if (!(L > 0)) return [0, 0, 0];
    return scl(T, t >= 1 ? 1 : Math.exp((1 - t) * Math.log(1e-30) + t * Math.log(L)) / L);
  }
  if (t >= 1) return scl(v, R / r);
  return R > 0 ? scl(v, Math.exp(t * (Math.log(R) - Math.log(r)))) : [0, 0, 0];
}
const learnPowLen = (r, n) => (r < 1e-20 && n > 0 ? 0 : aprPow(r, n));
// a point's level direction (x, y)/rho; on the z-axis the lab's rules read the longitude as 0, the x direction
const learnLevel = v => { const rho = Math.hypot(v[0], v[1]); return rho > 0 ? [v[0] / rho, v[1] / rho, 0] : [1, 0, 0]; };
// Mercator latitude of a point, read from z and rho (well behaved near the poles)
const learnMerc = v => { const rho = Math.hypot(v[0], v[1]); return rho > 0 ? Math.asinh(v[2] / rho) : v[2] > 0 ? Infinity : v[2] < 0 ? -Infinity : 0; };
const learnFlat = v => Math.abs(v[2]) <= 1e-12 * len(v);   // in the plane z = 0, for the wording
const learnLat = v => Math.atan2(v[2], Math.hypot(v[0], v[1]));
// the Lathe move: the angle from the axis e is multiplied, in the sheet of e and the point. f: the side a point on
// the axis itself is taken to lean to.
function learnSide(v, e, f) {
  const x = dot(v, e), p = sub(v, scl(e, x)), rho = len(p);
  return { x, rho, u: rho > 0 ? scl(p, 1 / rho) : f };
}
function learnOpen(v, e, f, n, t) {
  const r = len(v);
  if (!(r > 0)) return v;
  const s = learnSide(v, e, f), a = Math.atan2(s.rho, s.x) * (1 + t * (n - 1));
  return add(scl(e, r * Math.cos(a)), scl(s.u, r * Math.sin(a)));
}

// One move: { key, name, say(a, b), at(v, t), hinge(v), sheet(v), all, line }. `f(v, t)` is only asked for 0 < t <= 1.
// at(v, t): where the point v is after the fraction t of the move. Every move works from the point it is given and
// nothing else, so the view can push any other point through the same chain.
// all: what the move does to every dot at once, as the end of a sentence that begins with the move's name.
// line: the direction of a line through the centre that the move works about, where the rule has one of its own.
function learnMove(key, name, f, say, o = {}) {
  return {
    key, name, all: o.all || '', line: o.line || null,
    at: (v, t) => (t > 0 ? f(v, Math.min(t, 1)) : [v[0], v[1], v[2]]),
    say,
    hinge: o.hinge || (() => null), sheet: o.sheet || (() => null),
  };
}
const LEARN_Z = () => [0, 0, 1], LEARN_X = () => [1, 0, 0];
const LEARN_PAGE = () => [[1, 0, 0], [0, 1, 0]], LEARN_YZ = () => [[0, 1, 0], [0, 0, 1]];
const learnMeridian = v => (len(v) > 0 ? [learnLevel(v), [0, 0, 1]] : null);
const learnLevelHinge = v => { if (!(len(v) > 0)) return null; const u = learnLevel(v); return [-u[1], u[0], 0]; };

// The moves
// Modifiers: each ticked coordinate goes to its mirror value, through 0.
function learnMirror(space, abs, flip) {
  const on = [!!abs[0], space > 1 && !!abs[1], space > 2 && !!abs[2]], fl = [false, space > 1 && !!flip[0], space > 2 && !!flip[1]];
  if (!on.some(Boolean) && !fl.some(Boolean)) return null;
  const goal = v => v.map((x, i) => (on[i] ? Math.abs(x) : x) * (fl[i] ? -1 : 1));
  const names = ['|x|', '|y|', '|z|'].filter((s, i) => on[i]).concat(['flip y', 'flip z'].filter((s, i) => fl[i + 1]));
  const f = (v, t) => { const g = goal(v); return t >= 1 ? g : v.map((x, i) => x + t * (g[i] - x)); };
  return learnMove('mirror', 'Mirror', f, (a, b) => {
    const ch = [0, 1, 2].filter(i => b[i] !== a[i] && !(b[i] === 0 && a[i] === 0)).map(i => `${'xyz'[i]} goes from ${learnNum(a[i], true)} to ${learnNum(b[i], true)}`);
    const which = names.length > 1 ? `The modifiers ${names.join(', ')} are ticked` : `The modifier ${names[0]} is ticked`;
    return ch.length ? `${which}, so before anything else ${ch.join(' and ')}, straight through 0.` : `${which}, but for this point that changes nothing.`;
  }, { all: (names.length > 1 ? `the modifiers ${names.join(', ')} are ticked` : `the modifier ${names[0]} is ticked`) + ', so '
    + (names.length > 1 ? 'every dot first goes straight to its mirror place'
      : on[0] ? 'every dot left of the centre goes straight across to its mirror place on the right'
        : on[1] ? 'every dot below the centre goes straight up to its mirror place above'
          : on[2] ? 'every dot under the flat plane goes straight up to its mirror place above it'
            : fl[1] ? 'every dot goes straight to its mirror place: up becomes down' : 'every dot goes straight to its mirror place on the other side of the flat plane') });
}
// The turn about the z-axis by (n - 1) times the angle around it. `what`: 'lean' (line, page), 'longitude' (space),
// 'flat' (the flat part of a point of space).
function learnTurnZ(n, space, what) {
  const f = (v, t) => learnRz(v, t * (n - 1) * Math.atan2(v[1], v[0]));
  const say = (a, b) => {
    const rho = Math.hypot(a[0], a[1]), th = Math.atan2(a[1], a[0]);
    if (space === 1) {
      const to = n * th, w = learnWrap(to);
      if (!(rho > 0)) return 'The point is 0. It has no side to lean to, so there is nothing to turn.';
      if (Math.abs(th) < 1e-12) return `A positive number leans 0° from the positive side, and 0° ${aprIs(n, 2) ? 'doubled' : aprIs(n, 3) ? 'tripled' : 'times ' + aprNum(n)} is still 0°. It stays where it is.`;
      const lands = Math.abs(Math.sin(to)) > 1e-9 ? `ends off the line, ${learnDeg(w)} round: on a line alone this power of a negative number has no answer`
        : Math.cos(to) > 0 ? 'lands on the positive side' : 'lands on the negative side again';
      if (aprIs(n, 1)) return 'A negative number leans 180° from the positive side. The power is 1, so the lean stays 180° and the point does not turn.';
      return `A negative number leans 180° from the positive side. ${learnMul(n)}${learnDeg(to)}${aprIs(w, 0) ? ', a full turn' : learnSame(to)}: the point swings through a direction the line does not have and ${lands}.`;
    }
    if (!(len(a) > 0)) return LEARN_NO_DIR;
    if (!(rho > 0)) return what === 'flat' ? 'The point is on the z-axis: its flat part (x, y) is 0, so there is nothing to turn.' : `The point is on the z-axis, where it has no ${what}. This turn leaves it where it is.`;
    const head = space === 2 ? `The point leans ${learnDeg(th)} from the positive x-axis.` : what === 'flat' ? `The flat part (x, y) of the point leans ${learnDeg(th)} from the positive x-axis.` : `The point’s longitude, its angle around the z-axis, is ${learnDeg(th)}.`;
    if (aprIs(n, 1)) return `${head} The power is 1, so it stays ${learnDeg(th)} and the point does not turn.`;
    if (Math.abs(th) < 1e-12) return `${head} Any number times 0° is still 0°, so the point does not turn.`;
    return `${head} ${learnMul(n)}${learnDeg(n * th)}${learnSame(n * th)}: the point turns by ${learnDeg(Math.abs((n - 1) * th))} about the z-axis.`;
  };
  return learnMove('turn', 'Turn', f, say, { hinge: LEARN_Z, sheet: LEARN_PAGE,
    all: learnAllTurn(n, space < 3 ? 'angle' : 'angle around the z-axis') + (what === 'flat' && !aprIs(n, 1) ? '; its height is not touched' : '') });
}
// The stretch: the length r goes to r^n (the lab's own capped power). rule: the whole power, asked only at the origin.
function learnStretch(n, rule) {
  const f = (v, t) => learnScale(v, learnPowLen(len(v), n), t, rule);
  return learnMove('stretch', 'Stretch', f, (a, b) => learnSayStretch(n, 'Its length', len(a), len(b)), { all: learnAllStretch(n, 'distance from the centre') });
}
// For a whole power above 1 the Stretch says outright that it is not doubling, with a number that tells the two
// apart: 3 squared is 9, 3 doubled is 6 (2 squared and 2 doubled are both 4).
const learnExample = n => (n <= 6 ? `3 would become ${aprNum(3 ** n)}, not ${aprNum(3 * n)}` : '');
function learnSayStretch(n, what, r, R, flat) {
  if (!(r > 0)) return R > 0 ? `${flat ? 'The flat part of the point is 0' : 'The point is at the origin'}, and this power sends it outward: to a length of ${learnNum(R)}.`
    : `${flat ? 'The flat part of the point is 0' : 'The point is at the origin: its length is 0'}, and 0 ${learnPowWord(n)} is still 0. It stays.`;
  if (aprIs(n, 1)) return `${what} is ${learnNum(r)}. The power is 1, so it stays ${learnNum(r)}.`;
  const tail = R >= 1e18 ? ' That is as far as the lab counts.' : aprIs(r, 1) ? ' A length of exactly 1 stays 1.'
    : n > 1 ? (r < 1 ? ' A length under 1 gets shorter.' : ' A length over 1 gets longer.') : n < 0 ? ' A negative power turns short into long and long into short.' : '';
  const ex = learnExample(n), not = !(n > 1) || !aprWhole(n) || R >= 1e18 || aprIs(r, 1) ? ''
    : (aprIs(n, 2) ? ' Squared means multiplied by itself, not doubled' : aprIs(n, 3) ? ' Cubed means multiplied by itself twice, not tripled' : ` That means multiplied by itself ${aprNum(n - 1)} times, not multiplied by ${aprNum(n)}`) + (ex ? `: ${ex}.` : '.');
  return `${what}, ${learnNum(r)}, is ${learnPowWord(n)}: ${learnNum(R)}.${not}${tail}`;
}
// took: the share of the height of c that the point's orbit takes in this step, where an orbit takes a share of it
// ("twinsbud", see twTake in 10-approaches.js); left out, all of c is added.
function learnShift(c, space, took) {
  const d = took === undefined ? c : [c[0], c[1], c[2] * took];
  const f = (v, t) => [v[0] + t * d[0], v[1] + t * d[1], v[2] + t * d[2]];
  return learnMove('shift', 'Add c', f, (a, b) => (space === 1 && Math.abs(a[1]) > 1e-9 * (1 + len(a))
    ? `Add c: the point moves by ${learnNum(c[0], true)} along the line, but it is still off the line: ${learnNum(Math.abs(a[1]))} out in the direction the line does not have.`
    : len(c) > 0
    ? `Add c: the point moves by ${learnPt(d, space)}, from ${learnPt(a, space)} to ${learnPt(b, space)}.` + (took === undefined ? '' : ` That is the flat part of c and ${learnNum(took)} of its height, the share this orbit still takes.`)
    : `c is 0 here, so nothing is added: the point stays at ${learnPt(a, space)}.`));
}
// Sphere inversions: the Mercator latitude m is multiplied along the point's own meridian (clamps as in MATH.mercator)
function learnLeanMerc(n) {
  const f = (v, t) => {
    const r = len(v);
    if (!(r > 0)) return v;
    const Z = v[2] / r, m0 = Math.atanh(clamp(Z, -0.999999, 0.999999)), m1 = clamp(n * m0, -20, 20), u = learnLevel(v);
    if (t < 1 && Math.abs(Z) > 0.999999) {     // closer to a pole than the lab's Mercator scale reaches: go evenly in latitude
      const l0 = learnLat(v), l = l0 + t * (Math.atan(Math.sinh(m1)) - l0);
      return [r * Math.cos(l) * u[0], r * Math.cos(l) * u[1], r * Math.sin(l)];
    }
    const m = m0 + t * (m1 - m0), h = r / Math.cosh(m);
    return [h * u[0], h * u[1], r * Math.tanh(m)];
  };
  const say = (a, b) => {
    if (!(len(a) > 0)) return LEARN_NO_DIR;
    if (learnFlat(a)) return 'The point lies in the flat plane: its latitude is 0°, and any number times 0° is 0°. It does not lean.';
    if (!(Math.hypot(a[0], a[1]) > 0)) return 'The point is on the z-axis, at a pole. On the scale a Mercator map uses a pole is endlessly far away, so the point stays at the pole, to within a hair.';
    const head = `Its latitude is ${learnDeg(learnLat(a))}, which is ${learnNum(learnMerc(a), true)} on the scale a Mercator map uses.`;
    if (aprIs(n, 1)) return `${head} The power is 1, so it stays there.`;
    return `${head} ${learnMul(n).replace(' it ', ' that number ')}${learnNum(learnMerc(b), true)}, which is latitude ${learnDeg(learnLat(b))}. On this scale a point can come close to a pole but never pass over it.`;
  };
  return learnMove('lean', 'Lean', f, say, { hinge: learnLevelHinge, sheet: learnMeridian,
    all: aprIs(n, 1) ? 'the power is 1, so no dot leans'
      : n > 1 ? 'every dot off the flat plane leans further towards the pole on its side, and never passes over it. Dots in the flat plane stay in it'
        : n > 0 ? 'every dot off the flat plane leans back towards it. Dots in the flat plane stay in it'
          : 'every dot off the flat plane leans over to the other side of it. Dots in the flat plane stay in it' });
}
function learnLift(lift) {
  const f = (v, t) => {
    const r = len(v);
    if (!(r > 0)) return v;
    const m0 = learnMerc(v), m = (isFinite(m0) ? m0 : m0 > 0 ? 20 : -20) + t * lift, u = learnLevel(v), h = r / Math.cosh(m);
    return [h * u[0], h * u[1], r * Math.tanh(m)];
  };
  const say = (a, b) => (len(a) > 0 ? `The Lift toward the pole dial adds ${learnNum(lift)} on the Mercator scale: the latitude goes from ${learnDeg(learnLat(a))} to ${learnDeg(learnLat(b))}.` : LEARN_NO_DIR);
  return learnMove('phase', 'Lift', f, say, { hinge: learnLevelHinge, sheet: learnMeridian,
    all: `every dot is pushed towards the ${lift < 0 ? 'lower' : 'upper'} pole, each along its own way round: the dial “Lift toward the pole”` });
}
// a dial that adds an angle to the longitude: a plain turn about the z-axis
function learnTurnDial(rad, label, name) {
  const say = (a, b) => {
    if (!(len(a) > 0)) return LEARN_NO_DIR;
    if (!(Math.hypot(a[0], a[1]) > 0)) return `The ${label} dial turns space by ${learnDeg(rad)} about the z-axis. The point is on that axis, so it stays.`;
    return `The ${label} dial adds ${learnDeg(rad)} to the longitude: it goes from ${learnDeg(Math.atan2(a[1], a[0]))} to ${learnDeg(Math.atan2(b[1], b[0]))}.`;
  };
  return learnMove('phase', name, (v, t) => learnRz(v, t * rad), say, { hinge: LEARN_Z, sheet: LEARN_PAGE,
    all: `all the dots turn together about the z-axis by ${learnDeg(rad)}: ` + (/phase/i.test(label) ? 'one of this approach’s dials adds that turn' : `the dial “${label}”`) });
}
// Sphere inversions, two planes: the turn about the x-axis that takes the point where foldk puts it
function learnFold(k) {
  const f = (v, t) => {
    const g = foldk(v, k);
    if (t >= 1) return g;
    return learnRx(v, t * learnWrap(Math.atan2(g[2], g[1]) - Math.atan2(v[2], v[1])));
  };
  const say = (a, b) => {
    if (!(Math.hypot(a[1], a[2]) > 0)) return len(a) > 0 ? 'The fold comes first. The point is on the x-axis, the crease of the fold, so it stays.' : 'The fold comes first. The point is at the origin, on the crease of the fold, so it stays.';
    const pa = Math.atan2(a[2], a[1]), pb = Math.atan2(b[2], b[1]);
    if (len(sub(a, b)) < 1e-12 * len(a)) return `The fold comes first, but it leaves this point alone: at ${learnDeg(pa)} around the x-axis it is already where the fold wants it.`;
    return `The fold comes first. Around the x-axis the point sits at ${learnDeg(pa)}, and the fold of ${aprNum(k)} planes carries it to ${learnDeg(pb)}.`;
  };
  return learnMove('fold', 'Fold', f, say, { hinge: LEARN_X, sheet: LEARN_YZ,
    all: 'every dot turns about the x-axis by its own amount. Dots on two sides of a crease go opposite ways' });
}
// Sphere inversions, soft mirror: the turn about the x-axis that takes the point where smFold puts it
function learnSoftMirror(q) {
  const f = (v, t) => {
    const g = smFold(v, q);
    if (t >= 1) return g;
    return learnRx(v, t * learnWrap(Math.atan2(g[2], g[1]) - Math.atan2(v[2], v[1])));
  };
  const say = (a, b) => {
    if (!(Math.hypot(a[1], a[2]) > 0)) return 'The mirror comes first. The point is on the x-axis, where the mirror is hinged, so it stays.';
    const pa = Math.atan2(a[2], a[1]), pb = Math.atan2(b[2], b[1]);
    if (len(sub(a, b)) < 1e-12 * len(a)) return `The mirror comes first, but it leaves this point alone: at ${learnDeg(pa)} around the x-axis it is on the flat plane’s side of the mirror.`;
    return `The mirror comes first. Around the x-axis the point sits at ${learnDeg(pa)}, and the mirror carries it to ${learnDeg(pb)}.`;
  };
  return learnMove('fold', 'Soft mirror', f, say, { hinge: LEARN_X, sheet: LEARN_YZ,
    all: 'every dot beyond the mirror turns about the x-axis to its mirror image. Dots beside a soft edge are turned by less' });
}
// Quaternion square: the angle from the axis is multiplied. tau: the tilt (0 for the Lathe), worked in the frame
// turned by the tilt, exactly as MATH.tilt does.
function learnLathe(n, tau, tilted) {
  const ex = [1, 0, 0], ey = [0, 1, 0];
  const f = (v, t) => learnRz(learnOpen(learnRz(v, tau), ex, ey, n, t), -tau);
  const side = v => learnSide(learnRz(v, tau), ex, ey);
  const axis = tilted ? 'the tilted axis' : 'the x-axis', pos = tilted ? 'the tilted axis' : 'the positive x-axis';
  const say = (a, b) => {
    if (!(len(a) > 0)) return LEARN_NO_DIR;
    const s = side(a), al = Math.atan2(s.rho, s.x), to = n * al, sb = side(b), end = Math.atan2(sb.rho, sb.x);
    const head = tilted ? `Measured from the tilted axis (the Tilt of the axis dial is at ${learnDeg(tau)}), the point leans ${learnDeg(al)}.` : `The point leans ${learnDeg(al)} away from the positive x-axis.`;
    if (aprIs(n, 1)) return `${head} The power is 1, so the lean stays ${learnDeg(al)}.`;
    if (!(s.rho > 0) && s.x > 0) return `The point lies on ${pos}: its lean is 0°, and any number times 0° is 0°. It does not turn.`;
    const past = to > PI + 1e-9 || to < -1e-9 ? ` That is past the axis, so it ends ${learnDeg(end)} from ${pos}, on the far side.` : '';
    if (!(s.rho > 0)) return `The point lies on ${axis}, on the far side of the origin: it leans 180° and has no side to lean to, so the lab swings it through the ${tilted ? 'flat plane' : 'y direction'}. ${learnMul(n)}${learnDeg(to)}: it ${end < 0.01 ? 'lands on ' + pos : `ends ${learnDeg(end)} from ${pos}`}.`;
    return `${head} ${learnMul(n)}${learnDeg(to)}, in the flat sheet that holds ${axis} and the point.${past}`;
  };
  return learnMove('turn', 'Turn', f, say, {
    all: aprIs(n, 1) ? 'the power is 1, so no dot turns' : `every dot’s angle away from ${axis} is ${learnTimes(n)}; it swings in the plane that holds that axis and the dot`,
    hinge: v => (len(v) > 0 ? learnRz(cross(ex, side(v).u), -tau) : null),
    sheet: v => (len(v) > 0 ? [learnRz(ex, -tau), learnRz(side(v).u, -tau)] : null),
  });
}
// Lathe: the angle round the x-axis times the spin multiplier
function learnSpin(spin) {
  const f = (v, t) => {
    const rho = Math.hypot(v[1], v[2]);
    if (!(rho > 0)) return v;
    const p = Math.atan2(v[2], v[1]) * (1 + t * (spin - 1));
    return [v[0], rho * Math.cos(p), rho * Math.sin(p)];
  };
  const say = (a, b) => {
    if (!(Math.hypot(a[1], a[2]) > 0)) return 'The point is on the x-axis, where it has no angle round the axis. The spin leaves it where it is.';
    const p = Math.atan2(a[2], a[1]);
    return `The Spin multiplier dial is at ${aprNum(spin)}: the point’s angle round the x-axis, ${learnDeg(p)}, is multiplied by it and becomes ${learnDeg(spin * p)}${learnSame(spin * p)}.`;
  };
  return learnMove('spin', 'Spin', f, say, { hinge: LEARN_X, sheet: LEARN_YZ,
    all: `every dot’s angle round the x-axis is multiplied by ${aprNum(spin)}: the dial “Spin multiplier”` });
}
// Twisted quaternion square: the turn back about the z-axis by (n - 1) times the tilt
function learnBack(n, tau) {
  const ang = -(n - 1) * tau;
  const say = (a, b) => {
    if (Math.abs(ang) < 1e-12) return 'There is nothing to turn back: the tilt times (n − 1) is 0°.';
    const amount = `Then all of space turns back about the z-axis by ${learnDeg(Math.abs(ang))}` + (aprIs(n, 2) ? ', the tilt.' : `: the tilt of ${learnDeg(tau)} times ${aprNum(n - 1)}.`);
    if (!(Math.hypot(a[0], a[1]) > 0)) return `${amount} The point is on that axis, so it stays.`;
    return `${amount} The point’s longitude goes from ${learnDeg(Math.atan2(a[1], a[0]))} to ${learnDeg(Math.atan2(b[1], b[0]))}.`;
  };
  return learnMove('back', 'Turn back', (v, t) => learnRz(v, t * ang), say, { hinge: LEARN_Z, sheet: LEARN_PAGE,
    all: Math.abs(ang) < 1e-12 ? 'there is nothing to turn back, so no dot moves' : `all the dots turn back together about the z-axis by ${learnDeg(Math.abs(ang))}` });
}
// Mandelbulb: the latitude (from the flat plane) or, classic, the angle from the z-axis is multiplied in the
// meridian sheet; the phase of that angle is added in the same move, because a point that has passed over the
// pole no longer shows which way its angle was growing.
function learnLeanBulb(n, phase, classic, label) {
  const f = (v, t) => {
    const r = len(v);
    if (!(r > 0)) return v;
    const u = learnLevel(v), rho = Math.hypot(v[0], v[1]);
    const a0 = classic ? Math.atan2(rho, v[2]) : Math.atan2(v[2], rho), a = a0 + t * ((n - 1) * a0 + phase);
    const h = r * (classic ? Math.sin(a) : Math.cos(a));
    return [h * u[0], h * u[1], r * (classic ? Math.cos(a) : Math.sin(a))];
  };
  const say = (a, b) => {
    if (!(len(a) > 0)) return LEARN_NO_DIR;
    const rho = Math.hypot(a[0], a[1]), a0 = classic ? Math.atan2(rho, a[2]) : Math.atan2(a[2], rho), mid = n * a0, to = mid + phase;
    const rb = Math.hypot(b[0], b[1]), end = classic ? Math.atan2(rb, b[2]) : Math.atan2(b[2], rb);
    const head = classic ? `Its angle from the z-axis is ${learnDeg(a0)}.` : learnFlat(a) ? 'The point lies in the flat plane: its latitude is 0°.' : `Its latitude is ${learnDeg(a0)}.`;
    const grow = aprIs(n, 1) ? ` The power is 1, so it stays ${learnDeg(a0)}.` : !classic && learnFlat(a) ? ' Any number times 0° is 0°.' : ` ${learnMul(n)}${learnDeg(mid)}.`;
    const add1 = phase ? ` The ${label} dial adds ${learnDeg(phase)}: ${learnDeg(to)}.` : '';
    const over = classic ? (to > PI + 1e-9 || to < -1e-9) : Math.abs(to) > PI / 2 + 1e-9;
    const past = over ? (classic ? ` That is past the axis, so it ends ${learnDeg(end)} from the z-axis, on the far side.` : ` That is past the pole, so it comes down the far side, at latitude ${learnDeg(end)}.`) : '';
    const leaves = classic && learnFlat(a) && Math.abs(b[2]) > 1e-9 * len(b) ? ' The point leaves the flat plane.' : '';
    return head + grow + add1 + past + leaves;
  };
  return learnMove('lean', 'Lean', f, say, { hinge: learnLevelHinge, sheet: learnMeridian,
    all: (aprIs(n, 1) ? `the power is 1, so every dot keeps its angle ${classic ? 'from the z-axis' : 'above the flat plane'}` : `every dot’s angle ${classic ? 'from the z-axis' : 'above the flat plane'} is ${learnTimes(n)}`)
      + (phase ? `, and one of this approach’s dials adds ${learnDeg(phase)}` : '') + (classic ? '. A dot may swing past the axis' : '. A dot may swing over a pole') });
}
// Split: the flat part (x, y) is stretched on its own, then the height on its own
function learnStretchFlat(m) {
  const f = (v, t) => {
    const rho = Math.hypot(v[0], v[1]), R = learnPowLen(rho, m), w = learnScale([v[0], v[1], 0], R, t, p => { const a = Math.atan2(p[1], p[0]) * m; return [R * Math.cos(a), R * Math.sin(a), 0]; });
    return [w[0], w[1], v[2]];
  };
  return learnMove('stretch', 'Stretch', f, (a, b) => learnSayStretch(m, 'The length of the flat part', Math.hypot(a[0], a[1]), Math.hypot(b[0], b[1]), true) + ' The height is not touched.',
    { all: learnAllStretch(m, 'distance from the z-axis', 'away from it', 'towards it') + '. Heights are not touched' });
}
function learnHeight(m) {
  const f = (v, t) => {
    const az = Math.abs(v[2]);
    if (!(az > 0)) return [v[0], v[1], 0];
    const R = aprPow(az, m);
    if (t >= 1) return [v[0], v[1], R * (v[2] < 0 ? Math.cos(PI * m) : 1)];
    return [v[0], v[1], Math.exp(Math.log(az) + t * (Math.log(R) - Math.log(az))) * (v[2] < 0 ? Math.cos(PI * (1 + t * (m - 1))) : 1)];
  };
  const say = (a, b) => {
    if (!(Math.abs(a[2]) > 0)) return `The height is 0, and 0 ${learnPowWord(m)} is 0. The point stays level.`;
    if (aprIs(m, 1)) return `The height is ${learnNum(a[2], true)}. The power is 1, so it stays.`;
    return `The height, ${learnNum(a[2])}, is ${learnPowWord(m)} on its own, like a number on a line: ${learnNum(b[2])}.`
      + (a[2] < 0 ? ' On the way it passes through 0: the shadow of a swing through a direction that space does not have.' : '');
  };
  return learnMove('own', 'Height', f, say, { all: aprIs(m, 1) ? 'the power is 1, so no dot moves' : `every dot’s height is ${learnPowWord(m)} on its own, like a number on a line. A dot under the flat plane passes through it` });
}
// Split, negative power: one sphere inversion with a mirror (y -> -y), as MATH.split ends
function learnInvert() {
  const most = Math.exp(APR_LOGCAP);
  const goal = u => { const L = len(u); return !(L * most > 1) ? [most, 0, 0] : [u[0] / L / L, -u[1] / L / L, u[2] / L / L]; };
  const f = (v, t) => {
    const g = goal(v), L = len(v);
    if (t >= 1) return g;
    if (!(L * most > 1)) return learnScale([0, 0, 0], most, t, () => g);
    return scl([v[0], (1 - 2 * t) * v[1], v[2]], Math.pow(L, -2 * t));   // y straight through 0, while everything is scaled by L^(-2t)
  };
  const say = (a, b) => {
    const L = len(a);
    if (!(L * most > 1)) return `A negative power ends by turning space inside out. The point is at the origin, which goes as far out as the lab counts: ${learnNum(len(b))}.`;
    return `A negative power ends by turning space inside out through the sphere of radius 1: the length goes from ${learnNum(L)} to ${learnNum(len(b))}, which is 1 divided by it, and y goes to its mirror value, from ${learnNum(a[1], true)} to ${learnNum(b[1], true)}.`;
  };
  return learnMove('own', 'Inside out', f, say, { all: 'space is turned inside out: every dot’s distance from the centre becomes 1 divided by it, and its y goes to the mirror value' });
}
// Two points side by side, about a line u of the flat plane (twStep and twBudStep in 10-approaches.js). terms(x, y, h)
// gives the rule's two extra terms for a point, and after them its sign and what its height is taken times where the
// rule has those. Seen from the line a point lies x along it, y across it and h high. The step is the quaternion square about
// the line, which doubles the angle from the line, with two moves before it:
//   To the front   a point behind the middle (x < 0) goes to the place in front that has the same answer: half a
//                  rotation about the z-axis, or, just behind the top, its mirror place across the line;
//   Push           the point goes to the direction whose doubling is the rule's answer. In the flat plane and on the
//                  upright plane on the line that is where it stands already.
const learnLineSee = (v, u) => [v[0] * u[0] + v[1] * u[1], u[0] * v[1] - u[1] * v[0], v[2]];
const learnLinePut = (p, u) => [p[0] * u[0] - p[1] * u[1], p[0] * u[1] + p[1] * u[0], p[2]];
// the two extra terms of twStep, under the roots of the across-part (b²) and of the height (a²)
function learnLineTerms(y, h, share, keep) {
  const y2 = y * y, h2 = h * h, s2 = Math.max(y2 + h2, 1e-300);
  return [keep * keep * (share ? h2 * share(h2 / s2) : h2 * h2 / s2), share ? y2 * share(y2 / s2) : y2 * y2 / s2];
}
// "twinsbud": a point near the place where the rule changes sign first moves a little out or in along its own
// direction (twSeamPre in 10-approaches.js), so that the skin meets itself there.
function learnFit(u, sm) {
  const pre = v => {
    const [x, y, h] = learnLineSee(v, u), h2 = h * h;
    return twSeamPre(x, y, h, sm, -x / Math.max(Math.sqrt(h2 * twShare(h2 / Math.max(y * y + h2, 1e-300))), 1e-300) > TW_BACK ? -1 : 1);
  };
  const say = (a, b) => {
    const p = len(a) > 0 ? len(b) / len(a) : 1;
    if (Math.abs(p - 1) < 1e-6) return 'The point does not stand near the place where the rule changes sign. It stays.';
    return `The point stands near the place where the rule changes sign. It moves ${p > 1 ? 'out' : 'in'} along its own direction, from ${learnNum(len(a))} to ${learnNum(len(b))}, so that the skin meets itself there.`;
  };
  return learnMove('stretch', 'Fit', (v, t) => scl(v, Math.exp(t * Math.log(pre(v)))), say, { line: [u[0], u[1], 0],
    all: 'dots near the place where the rule changes sign move a little out or in, so that the skin meets itself there. The others stay' });
}
function learnFront(u, terms) {
  // 0: in front, it stays. 1: behind, half a rotation. 2: just behind the top, the mirror place.
  const side = v => {
    const [x, y, h] = learnLineSee(v, u);
    if (!(x < 0)) return 0;
    return -x / Math.max(Math.sqrt(terms(x, y, h)[0]), 1e-300) > TW_BACK ? 1 : 2;
  };
  const f = (v, t) => {
    const k = side(v);
    if (!k) return v;
    if (k === 1) return t >= 1 ? [-v[0], -v[1], v[2]] : learnRz(v, t * PI);
    const [x, y, h] = learnLineSee(v, u);
    return learnLinePut([(1 - 2 * t) * x, y, h], u);
  };
  const say = a => {
    if (!(len(a) > 0)) return 'The point is at the origin, so there is nothing to bring to the front.';
    const k = side(a);
    if (!k) return 'The point is in front of the middle, on the side the line points to. It stays.';
    if (k === 1) return 'The point is behind the middle. It rotates half way round the z-axis to the front: in the flat picture those two places have the same square.';
    return 'The point is just behind the top of the ball. It goes straight across to its mirror place in front. Points further back rotate half way round instead: where the two kinds meet, the rule jumps.';
  };
  return learnMove('fold', 'To the front', f, say, { line: [u[0], u[1], 0],
    hinge: v => (side(v) === 1 ? [0, 0, 1] : null),
    sheet: v => { const k = side(v); return k === 1 ? LEARN_PAGE() : k === 2 ? [[-u[1], u[0], 0], [0, 0, 1]] : null; },
    all: 'every dot behind the middle comes to the front: half way round the z-axis, or, just behind the top, straight across to its mirror place',
  });
}
function learnPush(u, terms) {
  // the direction, seen from the line, whose angle from the line is half that of the rule's answer
  const goal = v => {
    const [x, y, h] = learnLineSee(v, u), r = len(v);
    if (!(r > 0) || x < 0) return null;
    const [b2, a2, , m = 1] = terms(x, y, h);
    const X = x * x - y * y - h * h, Y = 2 * y * Math.sqrt(x * x + b2), H = 2 * h * m * Math.sqrt(x * x + a2), W = Math.hypot(Y, H);
    if (!(W > 1e-300)) return null;
    const A = Math.atan2(W, X) / 2, d = learnLinePut([Math.cos(A), Math.sin(A) * Y / W, Math.sin(A) * H / W], u);
    return len(sub(d, scl(v, 1 / r))) > 1e-12 ? d : null;
  };
  const f = (v, t) => {
    const d = goal(v), r = len(v);
    if (!d) return v;
    return scl(t >= 1 ? d : learnSlerp(scl(v, 1 / r), d, t), r);
  };
  const roll = v => { const p = learnLineSee(v, u); return Math.atan2(Math.abs(p[2]), Math.abs(p[1])); };
  const say = (a, b) => {
    if (!(len(a) > 0)) return LEARN_NO_DIR;
    const [, y, h] = learnLineSee(a, u), r = len(a);
    if (Math.abs(h) <= 1e-12 * r) return 'The point lies in the flat plane. There the rule is the flat rule, and nothing is pushed.';
    if (Math.abs(y) <= 1e-12 * r) return 'The point stands straight over the line. There the rule is the flat rule stood upright, and nothing is pushed.';
    const ang = Math.atan2(len(cross(a, b)), dot(a, b));
    if (ang < 1e-9) return 'The point stands between the flat plane and the upright plane on the line, but for this point the push comes to nothing.';
    return `The point stands between the flat plane and the upright plane on the line. It is pushed ${learnDeg(ang)} round the sphere, ${roll(b) > roll(a) ? 'away from the flat plane' : 'away from the upright plane'}. Without the push the next move would draw a bulb out into a ring.`;
  };
  const way = v => { const d = goal(v); if (!d) return null; const e = norm(v), w = sub(d, scl(e, dot(e, d))); return len(w) > 1e-12 ? [e, norm(w)] : null; };
  return learnMove('lean', 'Push', f, say, { line: [u[0], u[1], 0], hinge: v => { const s = way(v); return s ? cross(s[0], s[1]) : null; }, sheet: way,
    all: 'every dot between the flat plane and the upright plane on the line is pushed sideways, away from the nearer of the two. Dots in either plane stay' });
}
// The quaternion square about the line: the angle from the line is doubled, in the sheet of the line and the point.
function learnDoubleLine(u) {
  const e = [u[0], u[1], 0], side = [-u[1], u[0], 0];
  const say = (a, b) => {
    if (!(len(a) > 0)) return LEARN_NO_DIR;
    const s = learnSide(a, e, side), al = Math.atan2(s.rho, s.x);
    if (!(s.rho > 0) && s.x > 0) return 'The point lies on the line, in front: its angle from the line is 0°, and 0° doubled is 0°. It does not rotate.';
    return `The point stands ${learnDeg(al)} from the line. Squaring doubles that to ${learnDeg(2 * al)}, in the flat sheet that holds the line and the point.`;
  };
  return learnMove('turn', 'Rotate', (v, t) => learnOpen(v, e, side, 2, t), say, { line: e,
    all: 'every dot’s angle from the line is doubled; it swings in the plane that holds the line and the dot',
    hinge: v => (len(v) > 0 ? cross(e, learnSide(v, e, side).u) : null),
    sheet: v => (len(v) > 0 ? [e, learnSide(v, e, side).u] : null),
  });
}
// All of space rotates about the z-axis by the angle of the line, so that a point of the flat plane ends where the
// flat rule sends it.
function learnWithLine(ang) {
  const say = a => {
    if (Math.abs(ang) < 1e-12) return 'The line lies along the x-axis, so there is nothing to rotate.';
    const head = `The line stands ${learnDeg(ang)} from the x-axis, and its own angle is doubled too: all of space rotates by ${learnDeg(ang)} about the z-axis.`;
    return Math.hypot(a[0], a[1]) > 0 ? head : `${head} The point is on that axis, so it stays.`;
  };
  return learnMove('back', 'Rotate with the line', (v, t) => learnRz(v, t * ang), say, { hinge: LEARN_Z, sheet: LEARN_PAGE,
    all: Math.abs(ang) < 1e-12 ? 'the line lies along the x-axis, so no dot moves' : `all the dots rotate together about the z-axis by ${learnDeg(ang)}, the angle of the line` });
}
// "twinsalone" (twAlone in 10-approaches.js). ang is the angle of the line as the formula has it, and rot the angle
// of the same line taken the short way from the x-axis: the two are equal or half a round apart.
//   Square                the point goes to the direction of its three parts (twAloneParts), taken along the line
//                         as it stands, across it and up
//   Set the length        its length goes to the square of what it was
//   Rotate with the line  all of space rotates about the z-axis by rot
// The three parts are worked out as the formula does, from ang, and rotating twice by rot is rotating by twice ang,
// so the chain ends on twAlone for every point, those of the upright plane across the line among them.
// tip: the same three moves for "twinstip" (twTip), whose direction is called "along" and whose parts are twTipParts.
function learnAloneSquare(ang, rot, tip) {
  // u: the line as the formula has it. e: the line as it is drawn, the same direction or the opposite one (k)
  const u = [Math.cos(ang), Math.sin(ang)], k = rot === ang ? 1 : -1, e = [k * u[0], k * u[1]];
  const parts = v => (tip ? twTipParts : twAloneParts)(v[0] * u[0] + v[1] * u[1], u[0] * v[1] - u[1] * v[0], v[2]);
  // where the point goes: the direction of its three parts, at its own length
  const goal = v => { const w = parts(v), l = len(w); return l > 0 ? scl([w[0] * e[0] - w[1] * e[1], w[0] * e[1] + w[1] * e[0], w[2]], len(v) / l) : null; };
  const f = (v, t) => {
    const g = goal(v), r = len(v);
    if (!g) return v;
    return t >= 1 ? g : scl(learnSlerp(scl(v, 1 / r), scl(g, 1 / r), t), r);
  };
  // The words count along the line as it is drawn. s is the sign the formula takes, counted the same way: the sign
  // of x off the upright plane across the line, and on that plane the one the formula takes there.
  const say = (a, b) => {
    if (!(len(a) > 0)) return 'The point is at the origin: its three parts are 0, and it stays.';
    const xu = a[0] * u[0] + a[1] * u[1], x = k * xu, y = k * (u[0] * a[1] - u[1] * a[0]), s = k * (xu < 0 ? -1 : 1), w = parts(a);
    const on = Math.abs(x) <= 1e-12 * len(a), arc = Math.atan2(len(cross(a, b)), dot(a, b));
    if (tip) {
      // behind: the formula's s is −1, which shows as the across-part having the other sign than y·(the point's own side)
      const yu = u[0] * a[1] - u[1] * a[0], behind = yu !== 0 && (w[1] < 0) !== (yu < 0);
      return `Counted from “along”, the point is ${learnNum(x, true)} along, ${learnNum(y, true)} across and ${learnNum(a[2], true)} high.`
        + (behind ? ' It lies more than 30° behind straight up, so it lands on the mirror side.' : '')
        + ` It goes ${learnDeg(arc)} round the centre to the direction of its three parts: ${learnNum(w[0], true)} along, ${learnNum(w[1], true)} across, ${learnNum(w[2], true)} up.`;
    }
    return `The point is ${learnNum(x, true)} along the line${on ? ` (there s is taken as ${s < 0 ? '−1' : '1'})` : s < 0 ? ' (so s is −1)' : ''}, ${learnNum(y, true)} across it and ${learnNum(a[2], true)} high.`
      + ` It goes ${learnDeg(arc)} round the centre to the direction of its three parts: ${learnNum(w[0], true)} along, ${learnNum(w[1], true)} across, ${learnNum(w[2], true)} up.`;
  };
  const way = v => { const g = goal(v); if (!g) return null; const d = norm(v), j = norm(g), w = sub(j, scl(d, dot(d, j))); return len(w) > 1e-12 ? [d, norm(w)] : null; };
  return learnMove('own', 'Square', f, say, { line: [e[0], e[1], 0], hinge: v => { const p = way(v); return p ? cross(p[0], p[1]) : null; }, sheet: way,
    all: tip ? 'every dot goes round the centre to the direction of its three parts: along the “along” of its c, across it and up. A dot straight above the centre is laid down flat'
      : 'every dot goes round the centre to the direction of its three parts: along the line of its c, across it and up' });
}
function learnAloneLength(rule) {
  return learnMove('stretch', 'Set the length', (v, t) => learnScale(v, dot(v, v), t, rule), (a, b) => learnSayPower(2, len(a), len(b)), { all: learnAllStretch(2, 'distance from the centre') });
}
function learnAloneWith(rot, tip) {
  const what = tip ? '“Along”' : 'The line';
  const say = a => {
    if (Math.abs(rot) < 1e-12) return `${what} lies along the x-axis, so there is nothing to rotate.`;
    const head = `${what} stands ${learnDeg(rot)} from the x-axis, and its own angle is doubled too: all of space rotates by ${learnDeg(rot)} about the z-axis.`;
    return Math.hypot(a[0], a[1]) > 0 ? head : `${head} The point is on that axis, so it stays.`;
  };
  return learnMove('back', tip ? 'Rotate with “along”' : 'Rotate with the line', (v, t) => learnRz(v, t * rot), say, { hinge: LEARN_Z, sheet: LEARN_PAGE,
    all: tip ? 'every dot rotates about the z-axis by the angle of the “along” of its c' : 'every dot rotates about the z-axis by the angle of the line of its c' });
}
// Any other rule F: the direction goes the short way round the sphere to where the rule sends it. together: the
// length goes with it in the same move (used when the rule's length depends on the direction).
function learnOwn(F, together) {
  const f = (v, t) => {
    const r = len(v), T = F(v), L = len(T);
    if (!(r > 0)) return together ? learnScale(v, L, t, () => T) : v;
    if (!(L > 0)) return together ? [0, 0, 0] : v;
    if (t >= 1) return together ? T : scl(T, r / L);
    return scl(learnSlerp(scl(v, 1 / r), scl(T, 1 / L), t), together ? Math.exp(Math.log(r) + t * (Math.log(L) - Math.log(r))) : r);
  };
  const turnOf = (a, b) => { const c = cross(a, b); return Math.atan2(len(c), dot(a, b)); };
  const say = (a, b) => {
    if (!(len(a) > 0)) return len(b) > 0 ? `The point is at the origin, and the rule sends the origin outward: to a length of ${learnNum(len(b))}.` : LEARN_NO_DIR;
    if (!(len(b) > 0)) return 'The rule sends this point to the origin.';
    const ang = turnOf(a, b), lens = together ? ` Its length goes from ${learnNum(len(a))} to ${learnNum(len(b))} on the way.` : '';
    if (ang < 1e-9) return 'The rule keeps this direction, so the point does not turn.' + lens;
    if (ang > PI - 1e-9) return 'The rule sends this direction to the exact opposite one, half way round the sphere. No way round is shorter than another, so one is picked.' + lens;
    return `The rule sends this direction ${learnDeg(ang)} round the sphere, and the point goes there the short way.` + lens;
  };
  const way = v => { const T = F(v); if (!(len(v) > 0) || !(len(T) > 0)) return null; const d = norm(v), w = sub(norm(T), scl(d, dot(d, norm(T)))); return len(w) > 1e-12 ? [d, norm(w)] : null; };
  return learnMove('own', 'Turn', f, say, { hinge: v => { const s = way(v); return s ? cross(s[0], s[1]) : null; }, sheet: way,
    all: 'every dot swings round the centre, the short way, to the direction this approach sends it to' + (together ? ', and its distance from the centre changes on the way' : '') + '. Each by its own amount: Follow One point shows it for a single dot' });
}
// The words for the Stretch of a rule whose length is the plain power, |F(v)| = |v|^n: those of learnSayStretch,
// except that for a whole power above 1 the sentence opens with the contrast with doubling.
function learnSayPower(n, r, R) {
  if (!(n > 1) || !aprWhole(n) || !(r > 0) || R >= 1e18 || aprIs(r, 1)) return learnSayStretch(n, 'Its length', r, R);
  const how = aprIs(n, 2) ? 'multiplied by itself, not doubled' : aprIs(n, 3) ? 'multiplied by itself twice, not tripled' : `multiplied by itself ${aprNum(n - 1)} times, not multiplied by ${aprNum(n)}`;
  const ex = learnExample(n);
  return `Its length is ${how}: ${learnNum(r)} becomes ${learnNum(R)}${ex ? ', and ' + ex : ''}. A length under 1 gets shorter, a length over 1 gets longer.`;
}
// The stretch that follows learnOwn: the length goes to the rule's length, which must not depend on the direction.
// n: the power. Where the rule's length is the plain power of the point's length (to rounding), the move says so
// (learnSayPower).
function learnStretchTo(F, n, plain) {
  const f = (v, t) => learnScale(v, len(F(v)), t, F);
  const say = (a, b) => {
    const r = len(a), R = len(b);
    if (!(r > 0)) return R > 0 ? `The point is at the origin, and the rule sends the origin outward: to a length of ${learnNum(R)}.` : 'The point is at the origin, and it stays there.';
    if (Math.abs(R - learnPowLen(r, n)) <= 1e-9 * Math.max(1, R)) return learnSayPower(n, r, R);
    return `Then the length goes from ${learnNum(r)} to the rule’s length, ${learnNum(R)}.`;
  };
  // plain: the rule's length is the plain power of the dot's own, whatever its direction (probed by learnPlan)
  return learnMove('stretch', 'Stretch', f, say, { all: plain ? learnAllStretch(n, 'distance from the centre') : 'every dot’s distance from the centre goes to the one this approach gives it. Each by its own amount: Follow One point shows it for a single dot' });
}

// The plans
// the flat rule: the complex power of x + iy (on a line: of the number x, with y the hidden direction); z passes through
function learnFlatRule(v, n) {
  const r = Math.hypot(v[0], v[1]);
  if (r < 1e-20 && n > 0) return [0, 0, v[2]];
  const R = aprPow(r, n), p = Math.atan2(v[1], v[0]) * n;
  return [R * Math.cos(p), R * Math.sin(p), v[2]];
}
// does the rule F agree with G at a handful of ordinary points?
function learnAgree(F, G, pts) {
  return pts.every(p => { const a = F(p), b = G(p); return len(sub(a, b)) <= 1e-9 * Math.max(1, len(b)); });
}
// probes: a ring of 360 directions in the plane z = 0 (half a degree off the whole degrees, two lengths), and 8 numbers on the x-axis
const LEARN_PROBE_FLAT = Array.from({ length: 360 }, (x, k) => { const a = (k + 0.5) * PI / 180, r = k % 2 ? 1.2 : 0.8; return [r * Math.cos(a), r * Math.sin(a), 0]; });
const LEARN_PROBE_LINE = [-1.7, -1.1, -0.6, -0.2, 0.3, 0.8, 1.2, 1.9].map(x => [x, 0, 0]);
const LEARN_PROBE_DIRS = [[0.36, 0.48, 0.8], [-0.6, 0.64, 0.48], [0.28, -0.96, 0.0], [-0.48, -0.36, -0.8], [0.8, 0.0, -0.6], [0.0, 0.6, 0.8], [-0.936, 0.288, 0.2]];

// The entries that do not follow the flat rule at the power 2 with their dials at the starting values: on the
// x-axis (space 1) or in the plane z = 0 (space 2). Found by the probe, not listed by hand, and found once.
const LEARN_ODD = {};
function learnOdd(space) {
  return LEARN_ODD[space] || (LEARN_ODD[space] = APPROACHES.filter(a =>
    !learnAgree(v => MATH[a.id](v, 2, specDefaults(a.params || []), [0, 0, 0]), v => learnFlatRule(v, 2), space === 1 ? LEARN_PROBE_LINE : LEARN_PROBE_FLAT)));
}
// learnPlan({ space, id, params, n, c, abs, flip, carry, kind, z }) -> { moves: [Move], note, carry }
//   space 1 | 2 | 3;  id an approach id;  params that approach's dials (S.param[id]);  n the power;
//   c a 3-vector;  abs [0|1, 0|1, 0|1] and flip [flip y, flip z]: the modifiers (S.abs, S.flip);
//   kind 'm' for a dot of a Mandelbrot picture, which is its own c; anything else: one c for the whole picture.
//   An entry whose line belongs to the picture takes it for this kind and this c (twFor in 10-approaches.js).
//   z: the point the step starts from, for an entry whose last move depends on it ("twinsbud": how much of the height
//   of c the orbit takes in this step).
function learnPlan(o) {
  const space = o.space === 1 || o.space === 2 ? o.space : 3;
  const A = APPROACHES.find(a => a.id === o.id);
  const id = A.id, q = Object.assign(specDefaults(A.params || []), o.params);
  const n = o.n;
  const c = [+o.c[0] || 0, space > 1 ? +o.c[1] || 0 : 0, space > 2 ? +o.c[2] || 0 : 0];
  const abs = o.abs, flip = o.flip;
  const mirror = learnMirror(space, abs, flip);
  // An entry whose orbit carries something (CARRY in 10-approaches.js) has no one squaring: what a step does depends on
  // what the orbit carries when the step begins. o.carry is that (left out: a fresh orbit), and plan.carry(v) is what
  // the orbit carries after the step that starts at v, for the plan of the step after it.
  const car = space === 3 && CARRY[id] ? CARRY[id] : null;
  const car0 = car ? (o.carry !== undefined ? o.carry : car.start(q)) : null;
  const jul = o.kind !== 'm';
  const F = car ? v => twFor(jul, c, () => car.pw(car.step(car0, v, c, q), v, n)) : v => twFor(jul, c, () => MATH[id](v, n, q, c));
  const moves = mirror ? [mirror] : [];
  let note, took;

  if (space < 3) {
    const power = v => learnFlatRule(v, n);
    moves.push(learnTurnZ(n, space, 'lean'), learnStretch(n, power));
    // does the chosen approach, as its dials stand, give this same answer on the x-axis (line) or in the plane z = 0 (page)?
    const same = learnAgree(F, power, space === 1 ? LEARN_PROBE_LINE : LEARN_PROBE_FLAT), where = space === 1 ? 'on the x-axis' : 'in the plane z = 0';
    const odd = learnOdd(space), names = odd.map(a => `“${a.name}”`), list = names.length > 1 ? names.slice(0, -1).join(', ') + ' and ' + names[names.length - 1] : names[0];
    note = (space === 1
      ? 'On a line a number can lean only two ways from the positive side: 0° or 180°. The turn is the same turn as on a page, so a negative number has to swing through a direction the line does not have.'
      : 'On a page the point is turned and then stretched. That is ordinary multiplication of complex numbers.')
      + ` With a whole power and the dials at their starting values, every approach in the list does this ${where}.` + (odd.length === 1 ? ` The one exception is ${list}, which does not keep the flat picture.` : odd.length ? ` The exceptions are ${list}, which do not keep the flat picture.` : '')
      + (odd.some(a => a.id === id) ? (same ? ' As the power and its dials are set now, it happens to.' : '') : same ? '' : ` As the power and its dials are set now, “${A.name}” does not follow it ${where} either.`);
    if (space === 1 && !aprWhole(n)) note += ' With a power that is not a whole number a negative number does not come back to the line.';
  } else {
    const zero = F;                   // asked only for a point at the origin: where the rule itself sends it
    if (id === 'mercator' || id === 'fold' || id === 'softmirror') {
      if (id === 'fold') moves.push(learnFold(Math.max(2, q.planes || 2)));
      if (id === 'softmirror') moves.push(learnSoftMirror(q));
      moves.push(learnTurnZ(n, 3, 'longitude'), learnLeanMerc(n));
      const turn = id === 'mercator' ? aprRad(q.turn) : 0;
      if (turn) moves.push(learnTurnDial(turn, 'Turn', 'Add the turn'));
      if (+q.lift) moves.push(learnLift(+q.lift));
      moves.push(learnStretch(n, zero));
      note = (id === 'fold' ? 'The fold is not a turn of space: each point turns about the x-axis by its own amount, and points on two sides of a crease go opposite ways. After it the rule is the one-plane rule. ' : id === 'softmirror' ? 'The mirror is not a turn of space: a point beyond it goes to its mirror image, and a point on the flat plane’s side stays. After it the rule is the one-plane rule. ' : '')
        + 'The longitude is multiplied the way the lean is on a page. The latitude is multiplied on the scale a Mercator map uses, so a point comes closer to a pole but never passes over it.';
    } else if (id === 'lathe') {
      const spin = q.spin === undefined ? 1 : +q.spin || 1;
      // the Spin multiplier is odd, so the spin gives the same answer after the turn as before it (MATH.lathe)
      moves.push(learnLathe(n, 0, false));
      if (spin !== 1) moves.push(learnSpin(spin));
      moves.push(learnStretch(n, zero));
      note = 'The hinge is a different line for every point: the line square to the sheet that holds the x-axis and the point. It is the z-axis exactly when the point lies in the flat plane. A point on the negative x-axis has no side to lean to, and the lab swings it through the y direction.';
    } else if (id === 'tilt') {
      const tau = aprRad(q.tilt);
      moves.push(learnLathe(n, tau, true), learnBack(n, tau), learnStretch(n, zero));
      note = 'The Lathe move, measured from an axis tilted inside the flat plane, and then a turn back about the z-axis. For a point in the flat plane the two turns add up to the plain turn of a page, at every tilt.';
    } else if (id === 'bulb' || id === 'classic') {
      const classic = id === 'classic', ph = aprRad(classic ? q.theta : q.lat), lon = aprRad(classic ? q.phi : q.lon);
      moves.push(learnTurnZ(n, 3, 'longitude'), learnLeanBulb(n, ph, classic, classic ? 'θ phase' : 'Latitude phase'));
      if (lon) moves.push(learnTurnDial(lon, classic ? 'φ phase' : 'Longitude phase', 'Add the phase'));
      moves.push(learnStretch(n, zero));
      note = (classic ? 'The angle that is multiplied is measured from the z-axis. A point in the flat plane is 90° from that axis, so the lean throws it out of the plane: this approach does not keep the flat picture.'
        : 'Two angles are multiplied: the longitude, by a turn about the z-axis, and the latitude, by a lean along the point’s own meridian. The lean may carry the point over a pole.')
        + (ph ? ` The ${classic ? 'θ phase' : 'Latitude phase'} is shown inside the Lean move: once a point has passed over a pole it no longer shows which way its angle was growing, so the phase cannot be a move of its own.` : '');
    } else if (id === 'split') {
      const m = Math.abs(n);
      moves.push(learnTurnZ(m, 3, 'flat'), learnStretchFlat(m), learnHeight(m));
      if (n < 0) moves.push(learnInvert());
      note = 'The flat part (x, y) is turned and stretched as on a page, and the height is treated as a number on a line, on its own.'
        + (n < 0 ? ` A negative power is worked as the power ${aprNum(m)}, followed by one move that turns space inside out. In that move y goes straight through 0 to its mirror value, so a point on the y-axis passes through the origin.` : '');
    } else if ((id === 'twinswhole' || id === 'twinslong' || id === 'twinsbud' || id === 'twinsalone' || id === 'twinstip' || id === 'twinsnear' || id === 'twinsmid' || id === 'twinsleft') && n !== 2) {
      moves.push(learnTurnZ(n, 3, 'longitude'), learnLeanMerc(n), learnStretch(n, zero));
      note = 'At this power the rule is “Sphere inversions, one plane”: the longitude is multiplied, and the latitude on the scale a Mercator map uses.';
    } else if (id === 'twinswhole' || id === 'twinslong' || id === 'twinsbud') {
      const long = id !== 'twinswhole', bud = id === 'twinsbud', share = long ? twShare : null;
      // keep: how much of the across-part's extra term the entry keeps, which "twinslong" alone cuts down
      const [u, keep, W] = twFor(jul, c, () => [long ? twLongLine(c) : twWholeLine(c), id === 'twinslong' ? twLongKeep(c) : 1, bud ? twBudWake(c) : null]), ang = Math.atan2(u[1], u[0]);
      const terms = bud ? (x, y, h) => twBudTerms(x, y, h, u, W, c) : (x, y, h) => learnLineTerms(y, h, share, keep);
      const sm = bud ? twFor(jul, c, () => twBudSeam(c)) : null;
      // where the orbits take a share of the height of c, the share this orbit takes in the step that starts at o.z
      if (car && o.z && twFor(jul, c, () => twBudHigh(c))) took = twFor(jul, c, () => car.step(car0, mirror ? mirror.at(o.z, 1) : o.z, c, q)).e;
      if (sm) moves.push(learnFit(u, sm));
      moves.push(learnFront(u, (x, y, h) => learnLineTerms(y, h, share, keep)), learnPush(u, terms), learnDoubleLine(u), learnWithLine(ang), learnStretch(n, zero));
      note = `The line lies in the flat plane and belongs to the set: for this c it stands ${learnDeg(ang)} from the x-axis. “Rotate” is the move of “Quaternion square (Lathe)”, made about that line. “To the front” and “Push” are what this rule adds to it.`
        + (id !== 'twinsbud' ? '' : W ? ' Near the top, “Push” lays a point flat only if its copy lands beyond the next body’s far pinch point.' : ' For this c the two curves are not found, so the squaring is that of the entry above with its extra term whole.')
        + (sm ? ' “Fit” moves a point near the change of sign a little, so that the skin meets itself there.' : '');
    } else if (id === 'twinsalone') {
      // the line from c alone, as twAlone has it: a c with no flat part has the angle 0
      const ang = twAloneAngle(c), rot = ang > PI / 2 + 1e-12 ? ang - PI : ang;
      moves.push(learnAloneSquare(ang, rot), learnAloneLength(zero), learnAloneWith(rot));
      note = `The line lies in the flat plane at half the angle of c plus 90°. For this c that is ${learnDeg(ang)}` + (rot === ang ? '.' : `, the same line as ${learnDeg(rot)}.`)
        + ' “Square” is made about the line as it stands.'
        + (Math.hypot(c[0], c[1]) > 0 ? '' : ' This c has no flat part, so its angle is taken as 0.');
    } else if (id === 'twinstip' || id === 'twinsnear' || id === 'twinsmid' || id === 'twinsleft') {
      // "along" as the entry has it, drawn the short way from the x-axis
      const ang = id === 'twinstip' ? twTipAngle(c) : id === 'twinsnear' ? twNearAngle(c) : id === 'twinsmid' ? twAloneAngle(c) : 0;
      const rot = ang > PI / 2 + 1e-12 ? ang - PI : ang < -PI / 2 - 1e-12 ? ang + PI : ang;
      moves.push(learnAloneSquare(ang, rot, true), learnAloneLength(zero), learnAloneWith(rot, true));
      const how = id === 'twinstip' ? ' and is worked out from c: the middle point 0 is followed until it comes back to the middle body.'
        : id === 'twinsnear' ? ' and points from the middle at the nearer of the two points that a step of the flat rule leaves where they are.' : ', at half the angle of c plus 90°.';
      note = (id === 'twinsleft' ? '“Along” is the x-axis for every c.'
        : `“Along” lies in the flat plane${how} For this c it stands ${learnDeg(ang)} from the x-axis` + (rot === ang ? '.' : `, the same line as ${learnDeg(rot)}.`))
        + ' “Square” doubles the angle a point makes with “along”, so a point straight above the centre is laid down flat.';
    } else {
      // no simpler moves are written out: the direction, then the length. That split is true only when the rule's
      // length does not depend on the direction; otherwise both go in one move.
      const lens = [0.7, 1.3].map(r => LEARN_PROBE_DIRS.map(d => len(F(scl(norm(d), r)))));
      const even = lens.every(l => Math.max(...l) - Math.min(...l) <= 1e-9 * Math.max(...l));
      const plain = even && [0.7, 1.3].every((r, i) => Math.abs(lens[i][0] - learnPowLen(r, n)) <= 1e-9 * Math.max(1, lens[i][0]));
      if (even) moves.push(learnOwn(F, false), learnStretchTo(F, n, plain));
      else moves.push(learnOwn(F, true));
      note = `No simpler moves are written out for “${A.name}”. The point goes the short way round the sphere to the direction the rule sends it to` + (even ? ', and then its length goes to the rule’s length.' : ', and its length changes on the way: with these dials the rule’s length depends on the direction, so the two cannot be shown apart.')
        + (car ? ' In this entry an orbit carries something from step to step, and a squaring depends on it. The moves on show are those of the step on show: the first step is the first squaring of an orbit, and after “Next step” they are the moves of the squaring the orbit has come to.' : '');
    }
  }
  moves.push(learnShift(c, space, took));
  const plan = { moves, note };
  if (car) plan.carry = v => twFor(jul, c, () => car.step(car0, mirror ? mirror.at(v, 1) : v, c, q));
  return plan;
}
