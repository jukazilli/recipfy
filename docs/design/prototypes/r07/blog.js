document.querySelectorAll('[data-mdi]').forEach(el=>el.innerHTML=mdi(el.dataset.mdi));
const search=document.getElementById('blog-search');
if(search){
 let category='Todos';const buttons=[...document.querySelectorAll('[data-blog-category]')],items=[...document.querySelectorAll('[data-category][data-search]')];
 const normalize=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 function filter(){let query=normalize(search.value.trim());let visible=0;items.forEach(item=>{const match=(category==='Todos'||item.dataset.category===category)&&normalize(item.dataset.search).includes(query);item.hidden=!match;if(match)visible++});document.querySelector('.blog-latest').hidden=!items.slice(1).some(x=>!x.hidden);document.getElementById('articles-title').textContent=category==='Todos'&&!query?'Mais artigos':'Artigos';document.getElementById('blog-empty').hidden=visible!==0;}
 buttons.forEach(b=>b.addEventListener('click',()=>{category=b.dataset.blogCategory;buttons.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));filter()}));search.addEventListener('input',filter);
}
