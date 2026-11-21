document.querySelectorAll('.menu').forEach((menu) => {
  menu.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menu.open) {
      menu.open = false;
      menu.querySelector('summary').focus();
    }
  });
});

const form = document.querySelector('#project-brief');
if (form) {
  const query = new URLSearchParams(location.search);
  const service = form.elements.service;
  if ([...service.options].some((option) => option.value === query.get('service'))) {
    service.value = query.get('service');
  }
  const fieldLabels = { name: 'Name', email: 'Email', message: 'Project overview' };
  const output = document.querySelector('#brief-output');
  const preview = document.querySelector('#brief-text');
  const status = document.querySelector('#brief-status');
  const download = document.querySelector('#download-brief');
  let draft = '';

  function clearError(field) {
    field.removeAttribute('aria-invalid');
    document.getElementById(field.name + '-error').textContent = '';
  }

  form.addEventListener('input', (event) => {
    if (event.target.name in fieldLabels) clearError(event.target);
    if (draft) status.textContent = 'Your details have changed. Update the summary before downloading.';
    draft = '';
    download.disabled = true;
    output.hidden = true;
  });

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    let firstInvalid;
    Object.entries(fieldLabels).forEach(([name, label]) => {
      const field = form.elements[name];
      clearError(field);
      let error = '';
      if (!field.value.trim()) error = 'Enter your ' + label.toLowerCase() + '.';
      else if (!field.validity.valid) error = name === 'email' ? 'Enter a valid email address.' : 'Check this field.';
      if (error) {
        field.setAttribute('aria-invalid', 'true');
        document.getElementById(name + '-error').textContent = error;
        firstInvalid ??= field;
      }
    });
    if (firstInvalid) {
      status.textContent = 'Check the highlighted fields.';
      firstInvalid.focus();
      return;
    }
    const values = new FormData(form);
    draft = [
      'LandRealestate — Project brief',
      '',
      'Service: ' + service.selectedOptions[0].textContent,
      'Name: ' + values.get('name').trim(),
      'Email: ' + values.get('email').trim(),
      ...(values.get('phone').trim() ? ['Phone: ' + values.get('phone').trim()] : []),
      ...(values.get('location').trim() ? ['Location: ' + values.get('location').trim()] : []),
      '',
      'Project overview',
      values.get('message').trim()
    ].join('\n');
    preview.textContent = draft;
    output.hidden = false;
    download.disabled = false;
    status.textContent = 'Your summary is ready to review and download. Nothing has been sent.';
    output.focus();
  });

  download.addEventListener('click', () => {
    if (!draft) return;
    const url = URL.createObjectURL(new Blob([draft], {type: 'text/plain;charset=utf-8'}));
    const link = document.createElement('a');
    link.href = url;
    link.download = 'LandRealestate-project-brief.txt';
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    status.textContent = 'Your project brief has been downloaded.';
  });
}
