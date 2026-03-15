const DOLLAR_IN_EURO = 0.91;
const POUND_IN_EURO = 1.13;
const YEN_IN_EURO = 0.0068;
var total = 0;

function submitConvert() {
    var amount = document.forms["currency"]["amount"].value;
    var currencyType = document.forms["currency"]["currencyType"].value;
    var convertedAmount = 0;

    if (isNaN(amount) || amount <= 0) {
        alert("Please enter a valid amount");
    }
    else {
        if (currencyType == null || currencyType == "") {
            alert("Currency type must be selected.");
            return false;
        }

        else if (currencyType == "dollar") {
            convertedAmount = convertToEuro(amount, DOLLAR_IN_EURO);
            displayConversion(convertedAmount);

        }

        else if (currencyType == "pound") {
            convertedAmount = convertToEuro(amount, POUND_IN_EURO);
            displayConversion(convertedAmount);
        }

        else if (currencyType == "yen") {
            convertedAmount = convertToEuro(amount, YEN_IN_EURO);
            displayConversion(convertedAmount);
        }
    }
}

function convertToEuro(amount, conversion_rate) {
    euro = amount * conversion_rate;
    return euro.toFixed(2)
}

function displayConversion(convertedAmount) {
    var converted = document.getElementById("converted");
    converted.innerText = convertedAmount
}

function displayTotal(total) {
    var totalDisplay = document.getElementById("total");
    totalDisplay.innerText = total
}

function addToTotal() {
    var amount = document.forms["currency"]["amount"].value;
    var currencyType = document.forms["currency"]["currencyType"].value;
    var convertedAmount = 0;

    if (isNaN(amount) || amount <= 0) {
        alert("Please enter a valid amount");
    }
    else {
        if (currencyType == null || currencyType == "") {
            alert("Currency type must be selected.");
            return false;
        }

        else if (currencyType == "dollar") {
            convertedAmount = convertToEuro(amount, DOLLAR_IN_EURO);
            total = Number(total) + Number(convertedAmount);
            total = total.toFixed(2)
            displayTotal(total)
        }

        else if (currencyType == "pound") {
            convertedAmount = convertToEuro(amount, POUND_IN_EURO);
            total = Number(total) + Number(convertedAmount);
            total = total.toFixed(2)
            displayTotal(total)
        }

        else if (currencyType == "yen") {
            convertedAmount = convertToEuro(amount, YEN_IN_EURO);
            total = Number(total) + Number(convertedAmount);
            total = total.toFixed(2)
            displayTotal(total)
        }
    }
}