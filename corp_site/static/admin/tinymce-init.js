document.addEventListener('DOMContentLoaded', function () {
  if (window.tinymce) {
    tinymce.init({
      selector: 'textarea.tinymce',
      plugins: 'link lists image table code codesample',
      toolbar: 'undo redo | styles | bold italic underline | alignleft aligncenter alignright | bullist numlist | link image table | code',
      menubar: false,
      height: 460,
      convert_urls: false,
      branding: false,
    });
  }
});

