/* Beatlab Pro: instellingen voor de app (index.html) en de verkooppagina (pro.html).
   link:    de Stripe-betaallink (Payment Link) van Beatlab Pro. Leeg = de koopknop zegt "Binnenkort".
   hash:    SHA-256 van 'beatlab:' + de ontgrendelcode zonder streepjes, in hoofdletters.
            De code zelf staat bewust NIET in de repo. Nieuwe code? Maak de hash met:
            printf 'beatlab:%s' CODEZONDERSTREEPJES | sha256sum
   prijs:   wat de app en de verkooppagina tonen.
   contact: e-mailadres voor vragen over aankopen (leeg = niet tonen). */
window.BEATLAB_PRO={
  link:'',
  hash:'cf3b9fa604e42f87ca0febbbb5e2f93f60995e674179631931b3c3059ac0dc96',
  prijs:'€4,99',
  contact:'crew@phantasmaudio.nl'
};
/* gratis: deze levels (vanaf 0) zijn vrij, de rest is Pro. Eigen nummer is helemaal Pro. */
window.BEATLAB_GRATIS={guess:3,match:1};
window.beatlabCheckCode=async function(code){
  const c=String(code||'').toUpperCase().replace(/[^A-Z0-9]/g,'');
  if(!c||!window.crypto||!crypto.subtle)return false;
  const d=await crypto.subtle.digest('SHA-256',new TextEncoder().encode('beatlab:'+c));
  const h=Array.from(new Uint8Array(d),b=>b.toString(16).padStart(2,'0')).join('');
  return h===window.BEATLAB_PRO.hash;
};
