/* Bandeau cookies + Google Analytics : même logique et même clé de consentement que le reste du site. */
(function () {
  var GA_ID = 'G-SELVF2RX1X';
  var KEY = 'haveo_cookie_consent';
  var banner = document.getElementById('cookieBanner');
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function unset() { try { localStorage.removeItem(KEY); } catch (e) {} }
  function loadGA() {
    if (document.getElementById('ga-script')) return;
    var s = document.createElement('script');
    s.id = 'ga-script'; s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    function gtag() { dataLayer.push(arguments); }
    window.gtag = gtag;
    gtag('js', new Date());
    gtag('config', GA_ID, { anonymize_ip: true });
  }
  if (!banner) return;
  var c = get();
  if (c === 'accepted') loadGA();
  else if (c !== 'refused') banner.classList.add('active');
  document.getElementById('cookieAccept').addEventListener('click', function () { set('accepted'); banner.classList.remove('active'); loadGA(); });
  document.getElementById('cookieRefuse').addEventListener('click', function () { set('refused'); banner.classList.remove('active'); });
  var m = document.getElementById('manageCookies');
  if (m) m.addEventListener('click', function (ev) { ev.preventDefault(); unset(); banner.classList.add('active'); });
})();
