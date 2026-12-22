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


// Activate only after the lawyer has supplied a WeChat contact card.
const wechatCard = ""
const wechatLinks = document.querySelectorAll('[data-wechat]')
if(wechatCard && wechatLinks.length){
 const card=new Image()
 card.alt='苏珊珊律师个人微信二维码'
 card.onload=()=>{
   const modal=document.createElement('dialog')
   modal.id='wxmodal'
   modal.setAttribute('aria-labelledby','wechat-title')
   modal.innerHTML='<form method="dialog"><button class="dismiss" type="submit" aria-label="关闭">×</button></form><h2 id="wechat-title">添加苏律师微信</h2><p>请用微信扫一扫，或保存图片后在微信扫一扫中选择相册。</p><a class="line">查看二维码原图</a>'
   modal.querySelector('p').before(card)
   modal.querySelector('a').href=card.src
   document.body.append(modal)
   modal.addEventListener('click',e=>{
     if(e.target!==modal)return
     const r=modal.getBoundingClientRect()
     if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)modal.close()
   })
   wechatLinks.forEach(link=>{
     if(link.tagName==='A'){
       link.href=card.src
       link.textContent='添加微信'
     }
     link.setAttribute('aria-haspopup','dialog')
     link.setAttribute('aria-controls','wxmodal')
     link.addEventListener('click',e=>{
       if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return
       e.preventDefault()
       if(modal.showModal)modal.showModal()
       else location.href=card.src
     })
   })
   const row=$('[data-wechat-row]')
   if(row)row.hidden=false
 }
 card.src=wechatCard
}
