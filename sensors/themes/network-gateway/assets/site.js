document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('form[data-demo]').forEach((form) => {
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      form.reset();
      const message = form.querySelector('.form-msg');
      if (message) message.hidden = false;
    });
  });
});
