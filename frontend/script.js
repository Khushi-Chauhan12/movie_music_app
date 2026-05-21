async function signup(){

    const name =
        document.getElementById("name").value;

    const email =
        document.getElementById("email").value;

    const password =
        document.getElementById("password").value;

    const response = await fetch(
        "http://127.0.0.1:5001/signup",
        {
            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                name,
                email,
                password
            })
        }
    );

    const data = await response.json();

    alert(data.message);

}


async function login(){

    const email =
        document.getElementById("email").value;

    const password =
        document.getElementById("password").value;

    const response = await fetch(
        "http://127.0.0.1:5001/login",
        {
            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                email,
                password
            })
        }
    );

    const data = await response.json();

    alert(data.message);

}


async function searchMovie(){

    const query =
        document.getElementById("search").value;

    const response = await fetch(
        "http://127.0.0.1:5001/recommend",
        {
            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                query
            })
        }
    );

    const data = await response.json();

    // MOVIES
    const movies =
        document.getElementById("movies");

    movies.innerHTML = "";

    data.movies.forEach(movie => {

        movies.innerHTML += `

        <div class="card">

        <img src="${movie.img}">

        <p>${movie.name}</p>

        </div>

        `;

    });


    // SONGS
    const songs =
        document.getElementById("songs");

    songs.innerHTML = "";

    data.songs.forEach(song => {

        songs.innerHTML += `

        <div class="card">

        <img src="${song.img}">

        <p>${song.name}</p>

        </div>

        `;

    });

}


function voiceSearch(){

    const recognition =
        new webkitSpeechRecognition();

    recognition.start();

    recognition.onresult = function(event){

        document.getElementById("search")
        .value =
        event.results[0][0].transcript;

    }

}


function chatAI(){

    const q =
        document.getElementById("chatInput").value;

    alert(
        "AI Suggestion: " + q
    );

}