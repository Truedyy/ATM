// SIMPLE LOGIN SYSTEM
function register() {
const username = document.getElementById('regUsername').value;
const password = document.getElementById('regPassword').value;


if (!username || !password) {
alert('Please fill all fields');
return;
}


localStorage.setItem('username', username);
localStorage.setItem('password', password);
alert('Registration successful!');
showLogin();
}


function login() {
const username = document.getElementById('loginUsername').value;
const password = document.getElementById('loginPassword').value;


const savedUser = localStorage.getItem('username');
const savedPass = localStorage.getItem('password');


if (username === savedUser && password === savedPass) {
alert('Login successful!');
showBlog();
} else {
alert('Incorrect username or password');
}
}


function resetPassword() {
const user = document.getElementById('forgotUsername').value;
if (user === localStorage.getItem('username')) {
alert('Your password is: ' + localStorage.getItem('password'));
} else {
alert('Username not found');
}
}


function logout() {
showLogin();
}


// PUBLISH ARTICLE
function publishArticle() {
const title = document.getElementById('articleTitle').value;
const content = document.getElementById('articleContent').value;
const tag = document.getElementById('articleTags').value;


if (!title || !content) {
alert('Please fill all fields');
return;
}


alert('Article published under: ' + tag);
}