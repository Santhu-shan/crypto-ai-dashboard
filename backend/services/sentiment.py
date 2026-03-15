async function loadNews(){

let res = await fetch("http://127.0.0.1:5000/api/news");

let news = await res.json();

let list=document.getElementById("news");

news.forEach(n=>{

let li=document.createElement("li");

li.innerText=n.title + " (" + n.sentiment + ")";

list.appendChild(li);

});

}

loadNews();