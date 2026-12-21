// Display angles reported in R02. Only the diagram geometry changes.
const picker = document.querySelector('#select');
const choices = picker.querySelectorAll('button');
function selectAngle(choice) {
  const angle = choice.dataset.angle;
  const ratio = choice.textContent;
  const radians = Number(angle) * Math.PI / 180;
  const x = 300 + 82 * Math.sin(radians);
  const y = 62 + 82 * Math.cos(radians);
  document.querySelector('#arm').setAttribute('transform', 'rotate(-' + angle + ' 300 62)');
  document.querySelector('#sector').setAttribute('d', 'M300 144A82 82 0 0 0 ' + x + ' ' + y);
  document.querySelector('#theta').textContent = angle + '°';
  document.querySelector('#ratio').textContent = 'n = ' + ratio;
  const description = 'Reported angle ' + angle + ' degrees from vertical at ratio ' + ratio + '.';
  document.querySelector('#drawing').textContent = description;
  picker.querySelector('output').textContent = description;
  choices.forEach(button => button.setAttribute('aria-pressed', String(button === choice)));
  document.querySelectorAll('tbody tr').forEach(row =>
    row.classList.toggle('chosen', row.cells[0].textContent === ratio));
}
choices.forEach(button => button.addEventListener('click', () => selectAngle(button)));
selectAngle(picker.querySelector('[aria-pressed=true]'));
picker.hidden = false;
