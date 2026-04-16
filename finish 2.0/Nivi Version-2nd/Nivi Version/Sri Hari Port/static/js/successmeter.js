// successmeter.js — lightweight progress animator (graceful fallback)
document.addEventListener('DOMContentLoaded', function(){
  document.querySelectorAll('.success-meter').forEach(function(el){
    var pct = parseInt(el.dataset.percent || el.getAttribute('data-percent') || 0, 10);
    var bar = el.querySelector('.bar > span');
    if (!bar) return;
    // animate to percentage (defer slightly for layout)
    setTimeout(function(){ 
      bar.style.width = Math.max(0, Math.min(100, pct)) + '%'; 
    }, 120);
  });
});
