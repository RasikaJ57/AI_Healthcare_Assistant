const form=document.getElementById("chatForm");
const input=document.getElementById("userInput");
const chatBox=document.getElementById("chatBox");
const typing=document.getElementById("typing");
const sendButton=document.getElementById("sendButton");

function getCookie(name){
  const cookies=document.cookie?document.cookie.split(";"):[];
  for(let cookie of cookies){
    cookie=cookie.trim();
    if(cookie.startsWith(name+"=")) return decodeURIComponent(cookie.substring(name.length+1));
  }
  return "";
}
function addMessage(text,type){
  const row=document.createElement("div");
  row.className=`message ${type}`;
  if(type==="bot"){
    const avatar=document.createElement("div");
    avatar.className="avatar"; avatar.textContent="✚"; row.appendChild(avatar);
  }
  const bubble=document.createElement("div");
  bubble.className="bubble"; bubble.textContent=text; row.appendChild(bubble);
  chatBox.appendChild(row); chatBox.scrollTop=chatBox.scrollHeight;
}
async function sendMessage(message){
  const clean=message.trim(); if(!clean)return;
  addMessage(clean,"user"); input.value=""; typing.hidden=false; sendButton.disabled=true;
  try{
    const response=await fetch("/send-message/",{
      method:"POST",
      headers:{"Content-Type":"application/json","X-CSRFToken":getCookie("csrftoken")},
      body:JSON.stringify({message:clean})
    });
    const data=await response.json();
    if(!response.ok) throw new Error(data.error||"Request failed.");
    addMessage(data.reply,"bot");
  }catch(error){addMessage(error.message||"Unable to contact assistant. Please try again.","bot");}
  finally{typing.hidden=true;sendButton.disabled=false;input.focus();}
}
form.addEventListener("submit",event=>{event.preventDefault();sendMessage(input.value);});
document.querySelectorAll(".suggestion").forEach(button=>{
  button.addEventListener("click",()=>sendMessage(button.dataset.question));
});
