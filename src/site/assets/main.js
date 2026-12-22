const $=selector=>document.querySelector(selector)
const menu=$('#menu'), toggle=$('#hamb')
function show(open){
  menu.classList.toggle('open',open)
  toggle.setAttribute('aria-expanded',String(open))
}
toggle.onclick=()=>show(!menu.classList.contains('open'))
document.addEventListener('click',event=>{if(!event.target.closest('header'))show(false)})
document.addEventListener('keydown',event=>{
 if(event.key==='Escape'&&menu.classList.contains('open')){show(false);toggle.focus()}
})
const q=$('#q')
if(q){
 const buttons=[...document.querySelectorAll('.filters button')], rows=[...document.querySelectorAll('.entry')]
 function update(){
  let category=$('.filters [aria-pressed="true"]').textContent, n=0
  for(const row of rows){
   row.hidden=!(category==='全部'||row.dataset.filter.split(' ').includes(category))||!((row.textContent+row.dataset.filter+row.dataset.terms).replace(/\s/g,'').includes(q.value.replace(/\s/g,'')))
   if(!row.hidden)n++
  }
  $('#count').textContent='共 '+n+' 篇'
  $('#empty').hidden=!!n
  const u=new URL(location.href)
  if(category==='全部')u.searchParams.delete('type');else u.searchParams.set('type',category)
  history.replaceState(null,'',u)
 }
 function select(btn){buttons.forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));update()}
 buttons.forEach(b=>b.onclick=()=>select(b))
 q.oninput=update
 $('#reset').onclick=()=>{q.value='';select(buttons[0]);q.focus()}
 const params=new URLSearchParams(location.search)

 select(buttons.find(b=>b.textContent===params.get('type'))||buttons[0])
}
const toc=[...document.querySelectorAll('.toc a')]
if(toc.length){
 function mark(){
  let active=toc.filter(a=>$(a.hash).getBoundingClientRect().top<=110).pop()||toc[0]
  toc.forEach(a=>a===active?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'))
 }
 window.addEventListener('scroll',mark,{passive:true});mark()
}



const card = $('#wxmodal')
if(card && typeof card.showModal==='function'){
 document.querySelectorAll('a[data-wechat]').forEach(link=>{
   link.setAttribute('aria-haspopup','dialog')
   link.setAttribute('aria-controls','wxmodal')
   link.addEventListener('click',e=>{
     if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return
     e.preventDefault()
     card.showModal()
   })
 })
 card.addEventListener('click',e=>{
   if(e.target!==card)return
   const r=card.getBoundingClientRect()
   if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)card.close()
 })
}
