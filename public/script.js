const $ = id => document.getElementById(id);
const COL = {g:'#10B981', y:'#F59E0B', r:'#EF4444'};

// Collision-risk simulator (slider value = tenths of a nautical mile)
const range = $('cs-range');
function updateCollision() {
  const d = range.value / 10;
  $('cs-dist').textContent = d.toFixed(1);
  $('cargo-g').setAttribute('transform', `translate(${100 + d * 28} 36)`);
  let s, c, m;
  if (d > 5)      [s, c, m] = ['SAFE', COL.g, 'Vessel far away. Green light, no alarm.'];
  else if (d > 2) [s, c, m] = ['CAUTION', COL.y, 'Vessel approaching. Yellow light and warning chime.'];
  else            [s, c, m] = ['DANGER', COL.r, 'Collision risk! Red light and escalating audio alarm.'];
  $('cs-status').textContent = s; $('cs-status').style.background = c; $('cs-msg').textContent = m;
  $('led-g').style.opacity = s === 'SAFE' ? 1 : .2;
  $('led-y').style.opacity = s === 'CAUTION' ? 1 : .2;
  $('led-r').style.opacity = s === 'DANGER' ? 1 : .2;
}
range.addEventListener('input', updateCollision);
updateCollision();

// Boat stability demo
let mode = 'swell', angle = 0;
const modes = {
  swell:   ['NORMAL SWELL', COL.g, 'Routine rocking (about ±8°) is ignored. No false alarms.'],
  danger:  ['DANGEROUS TILT', COL.y, 'Sustained heavy tilt past a safe angle. Warning sounded.'],
  capsize: ['CAPSIZE DETECTED', COL.r, 'Severe capsize + water contact: SOS with GPS sent automatically.'],
};
document.querySelectorAll('.btns button').forEach(b => b.addEventListener('click', () => {
  mode = b.dataset.m;
  document.querySelectorAll('.btns button').forEach(x => x.classList.toggle('on', x === b));
  const [s, c, m] = modes[mode];
  $('st-status').textContent = s; $('st-status').style.background = c; $('st-msg').textContent = m;
}));
document.querySelector('[data-m=swell]').classList.add('on');
function frame(t) {
  const sw = Math.sin(t / 700);
  const target = mode === 'swell' ? sw * 8 : mode === 'danger' ? 28 + sw * 4 : 105;
  angle += (target - angle) * .06;
  $('tilt-g').setAttribute('transform', `rotate(${angle} 300 90)`);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
