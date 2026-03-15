const chart = LightweightCharts.createChart(
document.getElementById("chart"),
{width:900,height:500}
);

const candleSeries = chart.addCandlestickSeries();

async function loadCandles(){

let res = await fetch("http://127.0.0.1:5000/api/candles");

let data = await res.json();

candleSeries.setData(data);

}

loadCandles();