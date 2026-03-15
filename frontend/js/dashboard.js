async function loadData(){

let res = await fetch("http://127.0.0.1:5000/api/prices");

let data = await res.json();

document.getElementById("prediction").innerText =
"Predicted Price: $" + data.prediction.toFixed(2);

drawChart(data.history);

}