
function changeText() {
	// document.getElementById("welcome").innerHTML = "Hi";
	var party = document.getElementById("party");
	party.innerHTML = "This year's Christmas Party will be held on Saturday 17th December";
	party.style.color = 'blue';
	party.style.fontWeight = 'bold';
	party.style.padding = '1.5em';
	party.style.backgroundColor = 'grey';
	
	// var greet = document.getElementById("events").innerHTML;
	// alert(greet);
}

function changePicture() {
	var banner = document.getElementById("banner");
	banner.style.width = '80%';
	banner.style.borderColor = 'green';
}

function addText() {
	var party = document.getElementById("party");

	let text = document.createElement("p");
	party.after(text);
	text.id = 'addedText';
	text.style.color = 'red';
	text.style.fontSize = '2em';
	text.style.fontStyle = 'italic';
	text.innerText = 'Happy Easter!';

}