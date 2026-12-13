let APPS = [];
const list = document.getElementById('list');

function render(items){
  if(!items.length){ list.textContent='Ничего не найдено'; return; }
  list.innerHTML = items.map(a=>`
    <div class="card">
      <img src="${a.icon}" width="64" height="64" alt="">
      <div>
        <b>${a.name}</b> <small>v${a.version} · ${a.country}</small><br>
        <a href="${a.url}" target="_blank" rel="noopener">Открыть в App Store</a>
      </div>
    </div>`).join('');
}

fetch('/api/apps').then(r=>r.json()).then(d=>{APPS=d;render(APPS);})
  .catch(()=>list.textContent='Ошибка загрузки');

document.getElementById('q').addEventListener('input',e=>{
  const q=e.target.value.toLowerCase();
  render(APPS.filter(a=>a.name.toLowerCase().includes(q)));
});