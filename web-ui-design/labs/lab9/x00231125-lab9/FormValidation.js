function validateForm() {
  var firstName = document.forms["Contact"]["firstName"].value;
  var lastName = document.forms["Contact"]["lastName"].value;
  var street1 = document.forms["Contact"]["street1"].value;
  var street2 = document.forms["Contact"]["street2"].value;
  var town = document.forms["Contact"]["town"].value;
  var postCode = document.forms["Contact"]["postCode"].value; // postCode / County
  var country = document.forms["Contact"]["country"].value;
  var telephone = document.forms["Contact"]["telephone"].value;
  var messageDetails = document.forms["Contact"]["messageDetails"].value;

  var email = document.forms["Contact"]["email"].value;
  var atpos = email.indexOf("@");
  var dotpos = email.lastIndexOf(".");

  var subject = document.forms["Contact"]["subject"].value;

  if (firstName == null || firstName == "") {
    alert("First name must be filled out");
    return false;
  }

  else if (lastName == null || lastName == "") {
    alert("Last name must be filled out");
    return false;
  }

  else if (street1 == null || street1 == "") {
    alert("Street 1 must be filled out");
    return false;
  }

  else if (street2 == null || street2 == "") {
    alert("Street 2 must be filled out");
    return false;
  }

  else if (town == null || town == "") {
    alert("Town must be filled out");
    return false;
  }

  else if (postCode == null || postCode == "") {
    alert("County/Post Code must be selected");
    return false;
  }

  else if (country == null || country == "") {
    alert("Country must be selected");
    return false;
  }

  else if (telephone == null || telephone == "") {
    alert("Telephone must be filled out");
    return false;
  }

  else if (email == null || email == "") {
    alert("Email must be filled out");
    return false;
  }

  else if (atpos < 1 || dotpos < atpos + 2 || dotpos + 2 >= email.length) {
    alert("Not a valid e-mail address");
    return false;
  }

  else if (subject == null || subject == "") {
    alert("Subject must be selected");
    return false;
  }
  
  else if (messageDetails == null || messageDetails == "") {
    alert("Details must not be empty");
    return false;
  }
}