document.querySelector("input[type=file]").addEventListener("change", function(){

const fileName = this.files[0].name;

document.querySelector(".upload-box span").innerText = fileName;

});