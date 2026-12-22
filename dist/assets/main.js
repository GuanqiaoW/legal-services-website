const $=selector=>document.querySelector(selector)
const menu=$('#menu'), toggle=$('#hamb'), font=$('#font')
function show(open){
  menu.classList.toggle('open',open)
  toggle.setAttribute('aria-expanded',String(open))
}
toggle.onclick=()=>show(!menu.classList.contains('open'))
document.addEventListener('click',event=>{if(!event.target.closest('header'))show(false)})
document.addEventListener('keydown',event=>{
 if(event.key==='Escape'&&menu.classList.contains('open')){show(false);toggle.focus()}
})
function resize(large){
  document.documentElement.classList.toggle('large',large)
  font.setAttribute('aria-pressed',String(large))
  const label=font.querySelector('span')
  if(label)label.textContent=large?'标准字号':'大字号'
  else font.textContent=large?'标准字号':'字号'
}
try{resize(localStorage.getItem('textSize')==='large')}catch{}
font.onclick=()=>{
 const large=!document.documentElement.classList.contains('large')
 resize(large)
 try{localStorage.setItem('textSize',large?'large':'normal')}catch{}
}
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

const wxModal=$('#wxmodal')
if(wxModal){
 const field=$('#wxtext'), state=$('#copystate'), copy=$('.copyid')
 const tip=state.textContent
 document.querySelectorAll('.addwx').forEach(b=>b.addEventListener('click',()=>{
   state.textContent=tip
   copy.textContent=copy.dataset.done.startsWith('已复制手机号')?'复制手机号':'复制微信号'
   wxModal.showModal()
 }))
 $('.dismiss').onclick=()=>wxModal.close()
 wxModal.addEventListener('click',e=>{
   const r=wxModal.getBoundingClientRect()
   if(e.target===wxModal&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))wxModal.close()
 })
 field.onclick=()=>field.select()
 copy.onclick=async()=>{
   try{
     await navigator.clipboard.writeText(field.value)
     copy.textContent='已复制'
     state.textContent=copy.dataset.done+' 微信右上角“＋”中选择“添加朋友”，粘贴后搜索。'
   }catch{
     field.focus()
     field.select()
     state.textContent='浏览器未允许自动复制，请长按上方号码手动复制，再到微信“添加朋友”中搜索。'
   }
 }
}


document.querySelectorAll('a[data-contact]').forEach(link=>{
 const modal=document.getElementById('contact-'+link.dataset.contact)
 if(!modal?.showModal)return
 link.setAttribute('aria-haspopup','dialog')
 link.addEventListener('click',e=>{
   if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return
   e.preventDefault()
   modal.showModal()
 })
})
document.querySelectorAll('.contact-fallback').forEach(modal=>{
 modal.addEventListener('click',e=>{
   if(e.target!==modal)return
   const r=modal.getBoundingClientRect()
   if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)modal.close()
 })
})
