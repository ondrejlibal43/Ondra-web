// Plovoucí WhatsApp (jen mobil, viz mobile.css) a měření kliknutí na kontakty v GA4.
(function () {
  var float = document.getElementById('wa-float');
  var top = document.querySelector('.hero-wa');
  var contact = document.querySelector('.contact-box');
  function update() {
    if (!float) return;
    var past = top ? top.getBoundingClientRect().bottom < 60 : window.scrollY > 500;
    var r = contact && contact.getBoundingClientRect();
    float.classList.toggle('show', past && !(r && r.top < window.innerHeight && r.bottom > 0));
  }
  window.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  update();

  document.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (!a || !window.gtag) return;
    var h = a.href || '';
    var name = h.indexOf('https://wa.me/') === 0 ? (a.id === 'wa-float' ? 'click_whatsapp_float' : 'click_whatsapp')
      : h.indexOf('https://tidycal.com/') === 0 ? 'click_tidycal'
      : h.indexOf('mailto:') === 0 ? 'click_email'
      : /^https:\/\/(search\.google\.com\/local\/reviews|g\.page\/)/.test(h) ? 'click_google_reviews'
      : /^https:\/\/(www\.)?(linkedin|tiktok)\.com\//.test(h) ? 'click_social' : null;
    if (!name) return;
    var loc = a.id === 'wa-float' ? 'float'
      : a.closest('[class*="hero"]') ? 'hero'
      : a.closest('.contact-box') ? 'kontakt'
      : a.closest('footer, .footer') ? 'footer' : 'content';
    window.gtag('event', name, { page: window.location.pathname, link_location: loc, transport_type: 'beacon' });
  });
})();

document.querySelectorAll('.mmenu a').forEach(function(a){a.addEventListener('click',function(){a.closest('details').open=false;});});
